const swapTitle = () => {
    let titles = ['an Analyst          ', 'a Creator          ', 'a Problem Solver          ', 'an Engineer          ']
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

const hexPanels = document.getElementsByClassName('hexpanel');
const aboutDivider = document.getElementById("about-divider")
const chillins = aboutDivider.chil
Array.prototype.forEach.call(hexPanels, function(panel) {
    let tech = panel.getAttribute('data-technology')
    // console.log(tech)
    let info = document.getElementById(tech + '-info')
    panel.addEventListener("mouseover", () => {
        console.log(panel)
        aboutDivider.classList.remove('w-2')
        aboutDivider.classList.add('w-full')
        
        info.classList.remove('hidden')
    });
    panel.addEventListener("mouseout", () => { 
        console.log(panel)
        aboutDivider.classList.remove('w-full')
        aboutDivider.classList.add('w-2')
        info.classList.add('hidden')

    });
})



document.addEventListener('DOMContentLoaded', swapTitle)