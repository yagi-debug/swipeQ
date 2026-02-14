document.addEventListener('DOMContentLoaded', () => {
    // Force Tagline Font Size
    const tagline = document.querySelector('.p1-tagline-right');
    if (tagline) {
        // tagline.style.setProperty('font-size', '34px', 'important'); // Removed to let CSS control (20px)
        tagline.style.setProperty('line-height', '1.2', 'important'); // Ensure adequate spacing
    }

    // Force Layout Lift
    const bottomOffer = document.querySelector('.p1-bottom-offer');
    if (bottomOffer) {
        bottomOffer.style.setProperty('position', 'relative', 'important');
        bottomOffer.style.setProperty('bottom', '50px', 'important'); // Visual lift
        bottomOffer.style.setProperty('margin-bottom', '20px', 'important');
    }
});
