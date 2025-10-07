function highlightAll(classname) {
        var highlights = document.querySelectorAll('.' + classname)
        highlights.forEach(element => {
            element.classList.toggle('border-double')
            element.classList.toggle('border-purple-500')
        })
    }

function removeHighlight(classname) {
    var highlights = document.querySelectorAll('.' + classname);
    highlights.forEach(element =>{
        element.classList.toggle('border-double')
        element.classList.toggle('border-purple-500')
    })
}