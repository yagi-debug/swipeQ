
document.addEventListener('DOMContentLoaded', function () {
    const fvCta = document.querySelector('.fv-cta');
    const stickyFooter = document.getElementById('sticky-footer');

    // Elements to observe (Hide sticky footer when these are visible)
    const observeTargets = [
        document.querySelector('.fv-cta'),
        document.querySelector('.final-cta-section'),
        document.querySelector('.page-25 .faq-container'), // Hide on FAQ
        document.querySelector('.p25-footer-grid')         // Hide on Footer Grid
    ];

    if (stickyFooter) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                // Toggle visibility based on intersection
                // We want to hide if ANY of the targets are visible.
                // But IntersectionObserver fires for each target independently.

                // Simplified Logic: 
                // We add a class 'hide-sticky' to body or footer if target is visible.
                if (entry.isIntersecting) {
                    stickyFooter.classList.remove('is-visible');
                    stickyFooter.dataset.hiddenBy = entry.target.className; // Track who hid it
                } else {
                    // Only show if the one leaving is the one that hid it
                    if (stickyFooter.dataset.hiddenBy === entry.target.className) {
                        stickyFooter.classList.add('is-visible');
                        stickyFooter.dataset.hiddenBy = '';
                    } else if (!stickyFooter.dataset.hiddenBy) {
                        // If not hidden by anyone, show it
                        stickyFooter.classList.add('is-visible');
                    }
                }
            });
        }, {
            threshold: 0
        });

        observeTargets.forEach(target => {
            if (target) observer.observe(target);
        });
        // Initialize as visible
        stickyFooter.classList.add('is-visible');
    }
});
