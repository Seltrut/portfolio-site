var num = document.getElementById("gameBoard").childElementCount;
const faceValues = new Map([
  ["A", 14],
  ["J", 11],
  ["Q", 12],
  ["K", 13]
]);

var disabledDecks = 0;
var decksInGame = document.getElementsByName('deck').length
var gamestate = new Array(decksInGame).fill(0)
$('button').on('click', function(e) {
    console.log(this.id)
    console.log("DECKS IN GAME: " + decksInGame)
    let dir = this.getAttribute('dir')
    let decknum = this.getAttribute('decknum')
    console.log("num: " + num)
    
    console.log("dir: " + dir)
    console.log("decknum: " + decknum)
    let deck = $('#deck-'+decknum)
    
    let cardValue = deck.attr('value')
    $.getJSON("../api/card/"+num+"/", function(data, status){
        num = num + 1;
        checkIsDeckValid(deck, decknum, dir, cardValue, data.value, data.suit)
    });
})

function checkIsDeckValid(deck, decknum, dir, cardValue, nextCardValue, nextCardSuit) {
    deck.attr('value', nextCardValue)

    let trueCardValue = faceValues.has(nextCardValue) ? faceValues.get(nextCardValue) : nextCardValue;
    cardValue = faceValues.has(cardValue) ? faceValues.get(cardValue) : cardValue;
    //TODO: set up assets in S3
    $('#top-'+decknum).attr('src', 'thisisveryfake.mattbolopue.com/top/' + nextCardSuit + '.png').attr('alt', nextCardSuit + " " + nextCardValue)
    $('#bot-'+decknum).attr('src', 'thisisveryfake.mattbolopue.com/bottom/' + nextCardSuit + '.png').attr('alt', nextCardSuit + " " + nextCardValue)


    trueCardValue = Number(trueCardValue)
    cardValue = Number(cardValue)

    if(((dir == 'up') && (trueCardValue <= cardValue)) || ((dir == 'down') && (trueCardValue >= cardValue))) {
        //TODO: work on what it looks like
        deck.css('background-color', 'red').css('opacity','0.5');
        $('#play-' + decknum).find('*').attr('disabled', true)
        console.log("WORNG BUTTON CLICKED, DECK IS DEAD")
        gamestate[decknum-1] = 1
        disabledDecks = disabledDecks + 1;
    }

    if(isGameOver()) {
        console.log(gamestate)
        console.log(gamestate.length)
        var cookie = ""
        for(i = 0; i < gamestate.length; i++) {
            cookie = i % 3 == 0 && i > 0 ? cookie + '\n' : cookie;
            cookie = gamestate[i] == 0 ? cookie + "🟩": cookie + "🟥";
        }
        console.log(cookie)
        document.cookie="gamestate="+cookie
        /**
         * TODO: 
         * create gamestate cookie
         * show div that displays the gamestate and allows the user to share
         * blur everything behind the share div
         */
    }
}

function isGameOver(){
    return num > 50 || disabledDecks >= decksInGame
}