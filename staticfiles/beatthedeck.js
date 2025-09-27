var gamestateJSON;
var cardNum;

let midnight = new Date();
midnight.setUTCHours(23, 59, 59, 999);
const faceValues = new Map([
  ["A", 14],
  ["J", 11],
  ["Q", 12],
  ["K", 13]
]);

var disabledDecks = 0;
var decksInGame = document.getElementsByName('deck').length;
var gamestate;
var cardOrderNums;

/**
 * When a button is clicked, make an AJAX call to the backend to get the next card and play it on the deck
 */
$('button').on('click', function(e) {
    let dir = this.getAttribute('dir')
    let decknum = this.getAttribute('decknum')
    let deck = $('#deck-'+decknum)
    
    let cardValue = deck.attr('value')
    $.getJSON("../api/card/"+cardNum+"/", function(data, status){
        cardOrderNums[decknum-1] = cardNum
        cardNum = cardNum + 1;
        checkIsDeckValid(deck, decknum, dir, cardValue, data.value, data.suit)
    });
})

/**
 * Checks if the deck that was just played on is still playable.
 * Disables the deck if the value of the card played was opposite to the direction that the user clicked
 * @param {object} deck 
 * @param {number} decknum 
 * @param {string} dir 
 * @param {number} cardValue 
 * @param {number} nextCardValue 
 * @param {string} nextCardSuit 
 */
function checkIsDeckValid(deck, decknum, dir, cardValue, nextCardValue, nextCardSuit) {
    deck.attr('value', nextCardValue)

    let trueCardValue = faceValues.has(nextCardValue) ? faceValues.get(nextCardValue) : nextCardValue;
    cardValue = faceValues.has(cardValue) ? faceValues.get(cardValue) : cardValue;
    //TODO: set up assets in S3
    $('#top-'+decknum).attr('src', 'https://mb-portfolio-site-images.s3.us-east-2.amazonaws.com/cards/' + nextCardSuit + '.png').attr('alt', nextCardSuit + " " + nextCardValue)
    $('#bot-'+decknum).attr('src', 'https://mb-portfolio-site-images.s3.us-east-2.amazonaws.com/cards/' + nextCardSuit + '.png').attr('alt', nextCardSuit + " " + nextCardValue)
    $('#top-value-'+decknum).text(nextCardValue)
    $('#bot-value-'+decknum).text(nextCardValue)


    trueCardValue = Number(trueCardValue)
    cardValue = Number(cardValue)

    // If the direction of the new card played compared to the old card is opposite to the direction selected, disable the deck
    if(((dir == 'up') && (trueCardValue <= cardValue)) || ((dir == 'down') && (trueCardValue >= cardValue))) {
        //TODO: work on what it looks like
        disableDeck(decknum)
        gamestate[decknum-1] = 1
    }
    saveGameState(new Date(), gamestate, cardNum, cardOrderNums)

    if(isGameOver()) {
        displayGameEndScreen()
    }
}

/**
 * Check if the game is over based on the next card to play and the number of decks that have been disabled
 * @returns 
 */
function isGameOver(){
    return cardNum > 50 || disabledDecks >= decksInGame
}

document.addEventListener('DOMContentLoaded', function() {
    try {
        gamestateJSON = JSON.parse(localStorage.getItem('gamestate'))
    } catch (error) {
        gamestateJSON = null
    }
    
    let currentDate = new Date()
    if(gamestateJSON === null || !sameDay(currentDate, new Date(gamestateJSON.date))) {
        cardOrderNums = new Array(decksInGame)
        for(let i = 0; i < cardOrderNums.length; i++) {
            cardOrderNums[i] = i;
        }
        gamestate = new Array(decksInGame).fill(0);
    }
    else {
        cardOrderNums = gamestateJSON.orderNums
        gamestate = gamestateJSON.deckState

    }

    saveGameState(currentDate, gamestate, document.getElementById("gameBoard").childElementCount, cardOrderNums)

    gamestate = gamestateJSON.deckState
    cardNum = gamestateJSON.nextCardID

    for(let i = 0; i < gamestate.length; i++) {
        if(gamestate[i] == 1) {
            disableDeck(i+1)
        }
    }

    if(isGameOver()) {
        displayGameEndScreen();
    }
}, false)

/**
 * Determines if the two dates are the same, ignoring time
 * @param {Date} d1 
 * @param {Date} d2 
 * @returns {boolean}
 */
function sameDay(d1, d2) {
    return d1.getFullYear() === d2.getFullYear() &&
        d1.getMonth() === d2.getMonth() &&
        d1.getDate() === d2.getDate();
}

/**
 * Saves the gamestate to localstorage so the user can navigate away from the page and return to it later.
 * @param {Date} currentDate 
 * @param {Number[]} disabledDecks 
 * @param {Number} cardID 
 */
function saveGameState(currentDate, disabledDecks, cardID, cardOrderNums) {
    gamestateJSON = {
        date: currentDate,
        deckState: disabledDecks,
        nextCardID: cardID,
        orderNums: cardOrderNums
    }
    localStorage.setItem('gamestate', JSON.stringify(gamestateJSON))
    document.cookie= 'gamestate='+JSON.stringify(cardOrderNums)+';expires=' + midnight+';path=/'
}

/**
 * Disables the given deck.
 * @param {Number} deckNum 
 */
function disableDeck(deckNum) {
    let deck = $('#deck-'+deckNum)
    deck.css('background-color', 'red').css('opacity','0.5');
    $('#play-' + deckNum).find('*').attr('disabled', true)
    disabledDecks = disabledDecks + 1
}

/**
 * Displays the endgame screen with shareable results
 */
function displayGameEndScreen() {
    setTimeout(1000)
    document.getElementById('beatTheDeck').classList.add('blur-md')
    $('#gameover-screen').toggleClass('hidden')
    /**
     * TODO: This method
     */
    // console.log(gamestate)
    // console.log(gamestate.length)
    // var cookie = ""
    // for(i = 0; i < gamestate.length; i++) {
    //     cookie = i % 3 == 0 && i > 0 ? cookie + '\n' : cookie;
    //     cookie = gamestate[i] == 0 ? cookie + "🟩": cookie + "🟥";
    // }
    // console.log(cookie)
    // console.log('game is over, creating cookie')
}

function toast(toastDivId) {
    // $(toastDivId).toggleClass('animate-toast')
    $(toastDivId).toggleClass('hidden')
    $(toastDivId).toggleClass('flex')

}