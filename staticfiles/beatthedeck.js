// const initBeatTheDeck = () => {
//     var num = 0;
// }
var num = 0;
$('button').on('click', function(e) {
    console.log(this.id)
    let x = this.getAttribute('dir')
    let y = this.getAttribute('decknum')
    num = num + 1;
    console.log(x)
    console.log(y)
    console.log(num)
})

// let num = 0;
// document.addEventListener('DOMContentLoaded', initBeatTheDeck)