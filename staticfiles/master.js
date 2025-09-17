const initApp = () => {
    const hamburgerBtn = document.getElementById('hamburger-button')
    const mobileMenu = document.getElementById('mobile-menu')

    const toggleMenu = () => {
        mobileMenu.classList.toggle('hidden')
        mobileMenu.classList.toggle('flex')
    }

    hamburgerBtn.addEventListener('click', toggleMenu)
    mobileMenu.addEventListener('click', toggleMenu)

    swapTitle()
} 

const swapTitle = () => {
    let titles = ['an Analyzer          ', 'a Creator          ', 'a Problem Solver          ', 'an Engineer          ']
    let title = document.getElementById('job-title')
    let counter = 0
    let pointer = 0
    let word = titles[counter]
    let interval = setInterval(() => {
        title.innerHTML = title.innerHTML + word.charAt(pointer)
        pointer++;
        if(pointer > word.length && counter < titles.length-1) {
            pointer = 1;
            counter++;
            if(counter < titles.length) {
                title.innerHTML = 'a';
            } else {
                clearInterval(interval)
            }
            
            word = titles[counter]
        }
    }, 100)

}


document.addEventListener('DOMContentLoaded', initApp)