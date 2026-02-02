// Mobile menu toggle
function toggleMenu() {
    document.querySelector('.nav-links').classList.toggle('show');
}

// Form validation
const form = document.getElementById('contactForm');
if (form) {
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        let valid = true;

        const name = document.getElementById('name');
        const email = document.getElementById('email');
        const message = document.getElementById('message');

        // Clear previous errors
        document.querySelectorAll('.error-msg').forEach(el => el.textContent = '');
        document.querySelectorAll('input, textarea').forEach(el => el.classList.remove('error'));

        // Validate name
        if (name.value.trim() === '') {
            showError(name, 'Name is required');
            valid = false;
        }

        // Validate email
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (email.value.trim() === '') {
            showError(email, 'Email is required');
            valid = false;
        } else if (!emailRegex.test(email.value)) {
            showError(email, 'Please enter a valid email');
            valid = false;
        }

        // Validate message
        if (message.value.trim() === '') {
            showError(message, 'Message is required');
            valid = false;
        }

        // If valid, show success
        if (valid) {
            document.getElementById('formSuccess').textContent = 'Message sent successfully!';
            form.reset();
            setTimeout(() => {
                document.getElementById('formSuccess').textContent = '';
            }, 3000);
        }
    });
}

function showError(input, message) {
    input.classList.add('error');
    input.parentElement.querySelector('.error-msg').textContent = message;
}
