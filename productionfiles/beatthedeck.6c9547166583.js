var num = 10;
const faceValues = new Map([
  ["A", 1],
  ["J", 11],
  ["Q", 12],
  ["K", 13]
]);

$('button').on('click', function(e) {
    console.log(this.id)
    let dir = this.getAttribute('dir')
    let decknum = this.getAttribute('decknum')
    console.log(num)
    
    console.log(dir)
    console.log(decknum)
    let deck = $('#deck-'+decknum)
    
    let cardValue = deck.attr('value')
    //TODO: point request to live site
    $.getJSON({% url 'get_next_card' num %}, function(data, status){
        num = num + 1;
        checkIsDeckValid(deck, decknum, dir, cardValue, data.value, data.suit)
    });
})

function checkIsDeckValid(deck, decknum, dir, cardValue, nextCardValue, nextCardSuit) {
    deck.attr('value', nextCardValue)
    console.log("THIS IS THE NEXT CARD VALUE: " + nextCardValue)
    console.log("THIS IS THE NEXT CARD SUIT: " + nextCardSuit)

    let trueCardValue = faceValues.has(nextCardValue) ? faceValues.get(nextCardValue) : nextCardValue;
    //TODO: set up assets in S3
    $('#top-'+decknum).attr('src', 'thisisveryfake.mattbolopue.com/top/' + nextCardSuit + '.png').attr('alt', nextCardSuit + " " + nextCardValue)
    $('#bot-'+decknum).attr('src', 'thisisveryfake.mattbolopue.com/bottom/' + nextCardSuit + '.png').attr('alt', nextCardSuit + " " + nextCardValue)

    if(((dir == 'up') && (trueCardValue < cardValue)) || ((dir == 'down') && (trueCardValue > cardValue))) {
        deck.css('background-color', 'red').css('opacity','0.2');
        //TODO: Disable div and all it's children so user can no longer use this deck
        console.log("WORNG BUTTON CLICKED, DECK IS DEAD")
    }
}
