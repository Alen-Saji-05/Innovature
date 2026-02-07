function sanitizeInput(input) {
    if (typeof input !== 'string') return '';
    
    const element = document.createElement('div');
    element.textContent = input; // textContent escapes HTML
    return element.innerHTML;
}
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email) && email.length <= 100;
}
function isValidName(name) {
    return name.trim().length >= 2 && name.length <= 100;
}
function isValidMessage(message) {
    return message.trim().length >= 10 && message.length <= 1000;
}
const STORAGE_KEY = 'feedback_submissions';
const ITEMS_PER_PAGE = 5;
function getAllFeedback() {
    try {
        const data = localStorage.getItem(STORAGE_KEY);
        return data ? JSON.parse(data) : [];
    } catch (error) {
        console.error('Error reading from localStorage:', error);
        return [];
    }
}
function saveFeedback(feedback) {
    try {
        const allFeedback = getAllFeedback();
        allFeedback.unshift(feedback); // Add to beginning
        localStorage.setItem(STORAGE_KEY, JSON.stringify(allFeedback));
        return true;
    } catch (error) {
        console.error('Error saving to localStorage:', error);
        return false;
    }
}
function deleteFeedback(index) {
    try {
        const allFeedback = getAllFeedback();
        allFeedback.splice(index, 1);
        localStorage.setItem(STORAGE_KEY, JSON.stringify(allFeedback));
        return true;
    } catch (error) {
        console.error('Error deleting feedback:', error);
        return false;
    }
}
function clearAllFeedback() {
    try {
        localStorage.removeItem(STORAGE_KEY);
        return true;
    } catch (error) {
        console.error('Error clearing feedback:', error);
        return false;
    }
}
const feedbackForm = document.getElementById('feedbackForm');
const successMessage = document.getElementById('successMessage');
const nameInput = document.getElementById('name');
const emailInput = document.getElementById('email');
const messageInput = document.getElementById('message');
const charCount = document.getElementById('charCount');

if (feedbackForm) {
    // Character counter
    if (messageInput) {
        messageInput.addEventListener('input', function() {
            const count = this.value.length;
            charCount.textContent = `${count}/1000`;
        });
    }

    // Form submission
    feedbackForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        // Clear previous errors
        document.getElementById('nameError').textContent = '';
        document.getElementById('emailError').textContent = '';
        document.getElementById('messageError').textContent = '';
        successMessage.style.display = 'none';

        // Get and trim values
        const name = nameInput.value.trim();
        const email = emailInput.value.trim();
        const message = messageInput.value.trim();

        let hasError = false;

        // Validate name
        if (!isValidName(name)) {
            document.getElementById('nameError').textContent = 
                'Name must be at least 2 characters long';
            hasError = true;
        }

        // Validate email
        if (!isValidEmail(email)) {
            document.getElementById('emailError').textContent = 
                'Please enter a valid email address';
            hasError = true;
        }

        // Validate message
        if (!isValidMessage(message)) {
            document.getElementById('messageError').textContent = 
                'Message must be between 10 and 1000 characters';
            hasError = true;
        }

        if (!hasError) {
            // Sanitize inputs before saving
            const feedback = {
                name: sanitizeInput(name),
                email: sanitizeInput(email),
                message: sanitizeInput(message),
                timestamp: new Date().toISOString()
            };
            if (saveFeedback(feedback)) {
                // Reset form
                feedbackForm.reset();
                charCount.textContent = '0/1000';

                // Show success message
                successMessage.style.display = 'block';
                setTimeout(() => {
                    successMessage.style.display = 'none';
                }, 3000);
            } else {
                alert('Error saving feedback. Please try again.');
            }
        }
    });
}
let currentPage = 1;
const feedbackList = document.getElementById('feedbackList');
const feedbackCount = document.getElementById('feedbackCount');
const pagination = document.getElementById('pagination');
const prevBtn = document.getElementById('prevBtn');
const nextBtn = document.getElementById('nextBtn');
const pageInfo = document.getElementById('pageInfo');
const emptyState = document.getElementById('emptyState');
const clearAllBtn = document.getElementById('clearAllBtn');
function formatDate(isoString) {
    const date = new Date(isoString);
    const options = {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    };
    return date.toLocaleDateString('en-US', options);
}
function renderFeedback() {
    const allFeedback = getAllFeedback();
    const totalItems = allFeedback.length;
    if (feedbackCount) {
        feedbackCount.textContent = `Total submissions: ${totalItems}`;
    }
    if (totalItems === 0) {
        if (emptyState) emptyState.style.display = 'block';
        if (feedbackList) feedbackList.innerHTML = '';
        if (pagination) pagination.style.display = 'none';
        if (clearAllBtn) clearAllBtn.style.display = 'none';
        return;
    }
    if (emptyState) emptyState.style.display = 'none';
    if (clearAllBtn) clearAllBtn.style.display = 'inline-block';
    const totalPages = Math.ceil(totalItems / ITEMS_PER_PAGE);
    const startIndex = (currentPage - 1) * ITEMS_PER_PAGE;
    const endIndex = startIndex + ITEMS_PER_PAGE;
    const pageItems = allFeedback.slice(startIndex, endIndex);
    if (feedbackList) {
        feedbackList.innerHTML = pageItems.map((item, index) => {
            const realIndex = startIndex + index;
            return `
                <div class="feedback-item">
                    <div class="feedback-header">
                        <div>
                            <div class="feedback-name">${item.name}</div>
                            <div class="feedback-email">${item.email}</div>
                        </div>
                        <div class="feedback-date">${formatDate(item.timestamp)}</div>
                    </div>
                    <div class="feedback-message">${item.message}</div>
                    <button class="feedback-delete" onclick="deleteFeedbackItem(${realIndex})">
                        Delete
                    </button>
                </div>
            `;
        }).join('');
    }
    if (pagination && totalPages > 1) {
        pagination.style.display = 'flex';
        
        if (pageInfo) {
            pageInfo.textContent = `Page ${currentPage} of ${totalPages}`;
        }

        if (prevBtn) {
            prevBtn.disabled = currentPage === 1;
            prevBtn.onclick = () => {
                if (currentPage > 1) {
                    currentPage--;
                    renderFeedback();
                    window.scrollTo(0, 0);
                }
            };
        }

        if (nextBtn) {
            nextBtn.disabled = currentPage === totalPages;
            nextBtn.onclick = () => {
                if (currentPage < totalPages) {
                    currentPage++;
                    renderFeedback();
                    window.scrollTo(0, 0);
                }
            };
        }
    } else if (pagination) {
        pagination.style.display = 'none';
    }
}
function deleteFeedbackItem(index) {
    if (confirm('Are you sure you want to delete this feedback?')) {
        if (deleteFeedback(index)) {
            currentPage = 1; // Reset to first page
            renderFeedback();
        }
    }
}
if (clearAllBtn) {
    clearAllBtn.addEventListener('click', function() {
        if (confirm('Are you sure you want to delete ALL feedback? This cannot be undone.')) {
            if (clearAllFeedback()) {
                currentPage = 1;
                renderFeedback();
            }
        }
    });
}
if (feedbackList !== null || emptyState !== null) {
    renderFeedback();
}
