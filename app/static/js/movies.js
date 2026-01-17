// app/static/js/movies.js
document.addEventListener('DOMContentLoaded', function() {
    // Search with debounce
    let searchTimeout;
    const searchInput = document.querySelector('.search-input');
    
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                document.getElementById('filter-form').submit();
            }, 500);
        });
    }
    
    // Movie card interactions
    const movieCards = document.querySelectorAll('.movie-card');
    
    movieCards.forEach(card => {
        card.addEventListener('click', function(e) {
            if (!e.target.closest('.play-btn') && !e.target.closest('a')) {
                // In a real app, this would open movie details
                const movieId = this.getAttribute('data-id');
                showMovieDetails(movieId);
            }
        });
        
        // Hover effects
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-8px)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
    
    // Play button click
    const playButtons = document.querySelectorAll('.play-btn');
    
    playButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.stopPropagation();
            const card = this.closest('.movie-card');
            const movieId = card.getAttribute('data-id');
            playMovie(movieId);
        });
    });
    
    // User dropdown
    const userBtn = document.querySelector('.user-btn');
    const dropdown = document.querySelector('.dropdown-menu');
    
    if (userBtn && dropdown) {
        userBtn.addEventListener('click', function(e) {
            e.stopPropagation();
            dropdown.style.display = dropdown.style.display === 'block' ? 'none' : 'block';
        });
        
        // Close dropdown when clicking outside
        document.addEventListener('click', function(e) {
            if (!userBtn.contains(e.target) && !dropdown.contains(e.target)) {
                dropdown.style.display = 'none';
            }
        });
    }
    
    // Pagination active state
    const activePage = document.querySelector('.page-number.active');
    if (activePage) {
        activePage.style.fontWeight = 'bold';
        activePage.style.color = '#fff';
    }
    
    // Initialize tooltips
    initTooltips();
});

// Global functions (available in template)
function submitFormDelayed() {
    clearTimeout(window.searchTimeout);
    window.searchTimeout = setTimeout(() => {
        document.getElementById('filter-form').submit();
    }, 500);
}

function resetFilters() {
    const form = document.getElementById('filter-form');
    const inputs = form.querySelectorAll('input, select');
    
    inputs.forEach(input => {
        if (input.type === 'search') {
            input.value = '';
        } else if (input.tagName === 'SELECT') {
            input.selectedIndex = 0;
        }
    });
    
    form.submit();
}

// Helper functions
function showMovieDetails(movieId) {
    // In a real app, this would fetch and show movie details
    console.log('Showing details for movie:', movieId);
    
    // Show a notification
    showNotification('Детали фильма будут показаны здесь', 'info');
}

function playMovie(movieId) {
    // In a real app, this would start video playback
    console.log('Playing movie:', movieId);
    
    showNotification('Воспроизведение фильма', 'info');
}

function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 16px 24px;
        background: var(--netflix-dark);
        color: var(--netflix-white);
        border-radius: 4px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
        z-index: 10000;
        border-left: 4px solid var(--netflix-red);
        animation: slideInRight 0.3s ease;
    `;
    
    notification.textContent = message;
    
    // Add to DOM
    document.body.appendChild(notification);
    
    // Remove after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

function initTooltips() {
    const elements = document.querySelectorAll('[title]');
    
    elements.forEach(el => {
        el.addEventListener('mouseenter', function(e) {
            const tooltip = document.createElement('div');
            tooltip.className = 'tooltip';
            tooltip.textContent = this.getAttribute('title');
            
            tooltip.style.cssText = `
                position: absolute;
                background: var(--netflix-dark);
                color: var(--netflix-white);
                padding: 8px 12px;
                border-radius: 4px;
                font-size: 0.85rem;
                z-index: 10000;
                white-space: nowrap;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
                border: 1px solid var(--netflix-gray);
                pointer-events: none;
            `;
            
            document.body.appendChild(tooltip);
            
            const rect = this.getBoundingClientRect();
            tooltip.style.top = `${rect.top - tooltip.offsetHeight - 10}px`;
            tooltip.style.left = `${rect.left + (rect.width - tooltip.offsetWidth) / 2}px`;
            
            this.tooltip = tooltip;
        });
        
        el.addEventListener('mouseleave', function() {
            if (this.tooltip) {
                this.tooltip.remove();
                delete this.tooltip;
            }
        });
    });
}

// Add CSS animations for notifications
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);