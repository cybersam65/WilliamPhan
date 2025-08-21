document.addEventListener('DOMContentLoaded', () => {
    const countdownElements = document.querySelectorAll('.countdown');

    countdownElements.forEach(el => {
        const dueDateStr = el.dataset.due;
        const dueDate = new Date(dueDateStr);

        function updateCountdown() {
            const now = new Date();
            const diff = dueDate - now;

            if (diff > 0) {
                const days = Math.floor(diff / (1000 * 60 * 60 * 24));
                const hours = Math.floor((diff / (1000 * 60 * 60)) % 24);
                const minutes = Math.floor((diff / (1000 * 60)) % 60);
                const seconds = Math.floor((diff / 1000) % 60);

                el.textContent = `in ${days} day${days !== 1 ? 's' : ''}, `
                               + `${hours} hour${hours !== 1 ? 's' : ''}, `
                               + `${minutes} minute${minutes !== 1 ? 's' : ''}, `
                               + `${seconds} second${seconds !== 1 ? 's' : ''}.`;
            } else {
                const overdueDiff = now - dueDate;
                const overdueDays = Math.floor(overdueDiff / (1000 * 60 * 60 * 24));
                const overdueHours = Math.floor((overdueDiff / (1000 * 60 * 60)) % 24);
                const overdueMinutes = Math.floor((overdueDiff / (1000 * 60)) % 60);
                const overdueSeconds = Math.floor((overdueDiff / 1000) % 60);

                el.textContent = `by ${overdueDays} day${overdueDays !== 1 ? 's' : ''}, `
                               + `${overdueHours} hour${overdueHours !== 1 ? 's' : ''}, `
                               + `${overdueMinutes} minute${overdueMinutes !== 1 ? 's' : ''}, `
                               + `${overdueSeconds} second${overdueSeconds !== 1 ? 's' : ''}.`;
            }
        }

        updateCountdown(); // initial call
        setInterval(updateCountdown, 1000); // update every second
    });
});