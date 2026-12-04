// alert('hello team')

const toggleButton = document.getElementById('mobileicons');
const navLinks = document.getElementById('navitems');

toggleButton.addEventListener('click', () => {
    // navLinks.classList.add('show');
    // navLinks.classList.remove('show');
    navLinks.classList.toggle('show');
});