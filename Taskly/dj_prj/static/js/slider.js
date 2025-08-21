document.addEventListener('DOMContentLoaded', () => {
    const slider = document.querySelector('input[type="range"]');
    if (slider) {
        // Wrap slider and number in a container
        const wrapper = document.createElement('div');
        wrapper.classList.add('slider-container');

        // Create the number span
        const valueSpan = document.createElement('span');
        valueSpan.id = 'slider-value';
        valueSpan.style.fontWeight = 'bold'; // make it bold
        valueSpan.textContent = slider.value; // initial value

        // Insert wrapper before slider
        slider.parentNode.insertBefore(wrapper, slider);
        // Move slider and span into wrapper
        wrapper.appendChild(slider);
        wrapper.appendChild(valueSpan);

        // Update the number live
        slider.addEventListener('input', () => {
        valueSpan.textContent = slider.value;
        });
    }
});