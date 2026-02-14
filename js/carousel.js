document.addEventListener('DOMContentLoaded', function () {
    console.log("Carousel JS loaded v3");

    const container = document.querySelector('.carousel-container');
    const prevBtn = document.querySelector('.carousel-nav-layer.prev');
    const nextBtn = document.querySelector('.carousel-nav-layer.next');

    if (!container) {
        console.error("Carousel container not found");
        return;
    }

    // Use a fixed scroll amount or calculate it
    // Item width 300px + gap 20px = 320px
    const scrollAmount = 320;

    function scrollNext() {
        console.log("Next clicked");
        const maxScroll = container.scrollWidth - container.clientWidth;
        // Check if we are close to the end (within small tolerance)
        if (container.scrollLeft >= maxScroll - 5) {
            container.scrollTo({ left: 0, behavior: 'smooth' });
        } else {
            container.scrollBy({ left: scrollAmount, behavior: 'smooth' });
        }
    }

    function scrollPrev() {
        console.log("Prev clicked");
        // Check if we are at the beginning
        if (container.scrollLeft <= 5) {
            container.scrollTo({ left: container.scrollWidth, behavior: 'smooth' });
        } else {
            container.scrollBy({ left: -scrollAmount, behavior: 'smooth' });
        }
    }

    if (prevBtn) {
        prevBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            scrollPrev();
        });
    } else {
        console.error("Prev button not found");
    }

    if (nextBtn) {
        nextBtn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            scrollNext();
        });
    } else {
        console.error("Next button not found");
    }
});
