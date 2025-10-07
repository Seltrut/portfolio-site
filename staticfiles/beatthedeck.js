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
var gamewon = false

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
    gamewon = cardNum > 50
    return gamewon || disabledDecks >= decksInGame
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
    // deck.addClass('animate-flip-deck')
    // deck.toggleClass('hidden')
    // deck.toggleClass('hidden')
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

    let currentDate = new Date()
    let formattedDate = (currentDate.getMonth()+1) +'/' + currentDate.getDate() + '/' + currentDate.getFullYear()
    let winLose = gamewon ? "" : "couldn't "
    let remainingDecks = decksInGame - disabledDecks
    let deckEmojis = ""
    for(i = 0; i < gamestate.length; i++) {
        deckEmojis = i % 3 == 0 && i > 0 ? deckEmojis + '\n' : deckEmojis;
        deckEmojis = gamestate[i] == 0 ? deckEmojis + "🟩": deckEmojis + "🟥";
    }
    let shareText = "I " + winLose + "Beat The Deck today, I have " + remainingDecks + " decks left!\n" +formattedDate + "\n" + deckEmojis
    $('#results-text').text(shareText)
    $('#win-loss').text(gamewon ? "You won!!" : "Better luck next time\nTry again tomorrow!")
}

function toast(toastDivId) {
    console.log('clicked thing pls see me')
    // $(toastDivId).toggleClass('animate-toast')
    $(toastDivId).toggleClass('hidden')
    setTimeout(2000)
    $(toastDivId).toggleClass('hidden')
}

// const toast = document.getElementById('toast');
const shareButton = document.getElementById('share-button');
const shareScreenExit = document.getElementById('share-screen-exit')

shareButton.addEventListener('click', function(e) {
    console.log(e);
    console.log('share clicked')
    $('#toast').toggleClass('hidden')
    setTimeout(2000)
    $('#toast').toggleClass('hidden')
})

shareScreenExit.addEventListener('click', function(e) {
    console.log('exit button clicked')
})
// toast.addEventListener('')