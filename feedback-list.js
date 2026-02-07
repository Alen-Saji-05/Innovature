// Configuration
const ITEMS_PER_PAGE = 5;
let currentPage = 1;

// Format date for display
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

// Get feedback from localStorage
function getFeedbackData() {
    return JSON.parse(localStorage.getItem('feedbackData')) || [];
}

// Render feedback items for current page
function renderFeedback(page = 1) {
    const feedbackList = document.getElementById('feedbackList');
    const emptyState = document.getElementById('emptyState');
    const feedbackData = getFeedbackData();
    
    // Sort by timestamp (newest first)
    feedbackData.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
    
    // Check if empty
    if (feedbackData.length === 0) {
        feedbackList.innerHTML = '';
        emptyState.classList.remove('hidden');
        document.getElementById('pagination').innerHTML = '';
        return;
    }
    
    emptyState.classList.add('hidden');
    
    // Calculate pagination
    const startIndex = (page - 1) * ITEMS_PER_PAGE;
    const endIndex = startIndex + ITEMS_PER_PAGE;
    const paginatedData = feedbackData.slice(startIndex, endIndex);
    
    // Render feedback items
    feedbackList.innerHTML = paginatedData.map(item => `
        <div class="feedback-item">
            <div class="feedback-header">
                <div class="feedback-name">${item.name}</div>
                <div class="feedback-date">${formatDate(item.timestamp)}</div>
            </div>
            <div class="feedback-email">${item.email}</div>
            <div class="feedback-message">${item.message}</div>
        </div>
    `).join('');
    
    // Render pagination
    renderPagination(feedbackData.length, page);
}

// Render pagination controls
function renderPagination(totalItems, currentPage) {
    const pagination = document.getElementById('pagination');
    const totalPages = Math.ceil(totalItems / ITEMS_PER_PAGE);
    
    if (totalPages <= 1) {
        pagination.innerHTML = '';
        return;
    }
    
    let paginationHTML = '';
    
    // Previous button
    paginationHTML += `
        <button onclick="changePage(${currentPage - 1})" ${currentPage === 1 ? 'disabled' : ''}>
            ← Previous
        </button>
    `;
    
    // Page info
    paginationHTML += `
        <span class="page-info">Page ${currentPage} of ${totalPages}</span>
    `;
    
    // Next button
    paginationHTML += `
        <button onclick="changePage(${currentPage + 1})" ${currentPage === totalPages ? 'disabled' : ''}>
            Next →
        </button>
    `;
    
    pagination.innerHTML = paginationHTML;
}

// Change page
function changePage(page) {
    const feedbackData = getFeedbackData();
    const totalPages = Math.ceil(feedbackData.length / ITEMS_PER_PAGE);
    
    if (page < 1 || page > totalPages) {
        return;
    }
    
    currentPage = page;
    renderFeedback(currentPage);
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    renderFeedback(currentPage);
});
