function highlightAll(classname) {
        var highlights = document.querySelectorAll('.' + classname)
        highlights.forEach(element => {
            elemet.classList.toggle('border-double')
            element.classList.toggle('border-purple-500')
            // element.classList.toggle
            // element.style.border="3px solid red";
    })
    }

    function removeHighlight(classname) {
        var highlights = document.querySelectorAll('.' + classname);
        highlights.forEach(element =>{
            // element.classList.toggle('flex')
            // element.style.border="3px solid black";
            elemet.classList.toggle('border-double')
            element.classList.toggle('border-purple-500')
            //this is a comment
        })
    }