
document.addEventListener('DOMContentLoaded', function () {
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenuOverlay = document.getElementById('mobile-menu-overlay');
    const mobileMenuLinks = document.querySelectorAll('.mobile-menu-links a');

    if (mobileMenuBtn && mobileMenuOverlay) {
        mobileMenuBtn.addEventListener('click', function () {
            this.classList.toggle('active');
            mobileMenuOverlay.classList.toggle('active');
        });

        // Close menu when a link is clicked
        mobileMenuLinks.forEach(link => {
            link.addEventListener('click', function () {
                mobileMenuBtn.classList.remove('active');
                mobileMenuOverlay.classList.remove('active');
            });
        });
    }

    // Reserve Link Switching Logic
    // Reserve Link Switching Logic
    const PC_RESERVE_URL = "https://l.salons.jp/reservations/create?shopId=9f9d6fe1-f322-4a07-8e58-96545ea62701&menuId=RSV0015";
    const SP_RESERVE_URL = "https://l.salons.jp/reservations/create?shopId=9f9d6fe1-f322-4a07-8e58-96545ea62701&menuId=RSV0015";

    function updateReserveLinks() {
        const reserveLinks = document.querySelectorAll('.js-reserve-link');
        const isMobile = window.innerWidth <= 768;

        reserveLinks.forEach(link => {
            if (isMobile) {
                link.href = SP_RESERVE_URL;
                // link.target = "_blank"; 
            } else {
                link.href = PC_RESERVE_URL;
            }
        });
    }

    updateReserveLinks();
    window.addEventListener('resize', updateReserveLinks);
});
