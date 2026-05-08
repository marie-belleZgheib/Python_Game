1- Project description :
a main menu containing 2 games one game of guessing a code in different levels , a game of guessing a word and an exit function

2- How to run the program :
Go to a python code runner ( example : visual studio ) run the file named Marie- belle&Christelle.py , the output must be the main menu, the menu of each game and the guessing process

3 - Program features :
main menu : to display the main menu that :
● displaythemenucontainingthegamesandtheuserisaskedtoenter
his choice
● while the choice value is 1, 2 or 3 we go into an elif statement that
takes us to the menu of each game .
● iftheuser’schoiceis1hegoestothecodeguessinggamewherehe
is asked to enter the level that he would like to play( regular, hard, extreme ) , after choosing the level he plays until he loses ( one of the conditions is broken ) or when he wins ( he guess the code ) , if the player wins a message is displayed showing the time he took with a comment .
if the user’s choice is 2 he goes to the Hangman game where he is asked to enter the level that he would like to play (easy, medium,
hard) , after choosing the level he gets a hint of the word , if he guesses a letter he ’s safe and if he gets a wrong letter he loses one live from the 6 lives of the Hangman , after each round he is asked if he wants to stop playing by writing “n” or if he likes to continue . At the end of the game his score is displayed on screen ( each win he gets
+1 )

4- code guessing game explanation :
1- import random : to generate random numbers between 0 and 9 2- import time : to create a timer in hard and super hard modes
3- first function : evaluate_guess ( using as parameters 2 lists secret containing random digits and guess containing the digits enterred by the user ) that :
● checkthecorrectandinrightpositiondigitsbycomparingthe2lists element by element and calculating the sum where there is an equality 
● checkthecorrectwronglyplaceddigitsbycheckingifthedigitinthe guess list is anywhere in the secret list and calculating the sum , and we have to substract the number of correct positionned digits because they’re also counted when we check the digits .
● wereturntheresultcontainingbothofthesummations.
4-second function : regular_mode( no parameters ) that :
● generatesthesecretcodeof4differentdigitsbyusing
random.randint (0,9) and we make that code as a list by using list
comprehension
● useabooleanofhintstoknowiftheuserhasusedhishintornotyet
● whilethehintisnotusedweasktheusertoenter‘y’ifhewantstouse
it and we add .lower() so there is no difference between cappital and
lower case
● whenthehintisusedwechangethevalueofthebooleansoitcan’t
be used again
● theuserenteracodehaving4characterswicharedigitswhilehaving
2 errors handled when the lenght is not equal to 4 or the input is not
all digits
● weconverttheinputoftheusertoalistsowecancompareit’s
element with the secret digits by calling the evaluate_guess function that return the result containing the well placed digits and the correct but wrongly placed digits .
● webreakfromtheloopwhenthecodeenterredbytheuserissameas the secret code
5- third function : hard_mode ( no parameters ) that :
● generatesthesecretcodeof5differentdigitsbyusing
random.randint (0,9) and we make that code as a list by using list comprehension and the user have 120 secoonds , 1 hint and 15 attempts to guess the code .
● weinitializethevaluesbylimitingthenumberofguessesby10, checking if the user has used the hint , initializing the time and limiting the time at 60 seconds .
● whilewehaveremainingtimefromthe120seconds,remaining
●
attempts from the 15 attempts the user enter a code having 5 characters wich are digits while having 2 errors handled when the lenght is not equal to 5 or the input is not all digits .
while the hint is not used we ask the user to enter ‘y’ if he wants to use it and we add .lower() so there is no difference between cappital and lower case .
● weconverttheinputoftheusertoalistsowecancompareit’s element with the secret digits by calling the evaluate_guess function that return the result containing the well placed digits and the correct but wrongly placed digits .
● webreakfromtheloopwhenthecodeenterredbytheuserissameas the secret code so the user wins or when the remaining attempts are less than 0 or the remaining time is less than 1 so the user loses .
10
6- fourth function : extreme_mode ( no parameters ) that :
● generatesthesecretcodeof6digitsbyusingrandom.randint(0,9) and we make that code as a list by using list comprehension and the user have 180 secoonds , 0 hints and 15 attempts to guess the code .
● weinitializethevaluesbylimitingthenumberofguessesby15, initializing the time and limiting the time at 180 seconds .
● whilewehaveremainingtimefromthe180seconds,remaining attempts from the 15 attempts the user enter a code having 6 characters wich are digits while having 2 errors handled when the lenght is not equal to 6 or the input is not all digits .
● weconverttheinputoftheusertoalistsowecancompareit’s element with the secret digits by calling the evaluate_guess function that return the result containing the well placed digits and the correct but wrongly placed digits .
● webreakfromtheloopwhenthecodeenterredbytheuserissameas the secret code so the user wins or when the remaining attempts are less than 0 or the remaining time is less than 1 so the user loses .
7- fifth function : code_menu (no parameters) that :
● displaythemenucontainingtherulesofeachlevelandtheuseris
asked to enter his choice
● while the choice value is not 1, 2 or 3 we have an error handled and if
there is no error we go into an elif statement that takes us to the regular mode if the choice is 1 , the hard mode if the choice is 2 , the extreme mode if the choice is 3
● webreakfromtheloopwhenoneofthechoicesisselected

5- Hangman game explanation :
1- Words{} : dictionary containing words for each a corresponding hint
2- HANGMAN_STAGES = [] : a list containing the seven stages of the Hangman drawing
3- first function : choose_word that :
● asktheusertochooseadifficultylevel(easy,medium,hard)and
validates the input so the user cannot type something invalid .
● randomlypicksonewordanditshintandreturnthemtobeusedinthe
form the round dictionary
4- second funtion : display_progress (word, guessed) that :
● showsthecurrentstateofthewordandreplacesunguessedletters
with “_” .
● returnsthelistofcharacterstockeckiftheplayerfinishedtheword.
5- third function : guess_letter (guessed letters) that :
● askstheplayertoinputaletterandvalidatesthattheinputcontains
one letter ( not more or any other character or number ) and makes sure it is not already guessed . If valid, the function returns the guessed letter .
6- fourth function : play_round (no parameters) that :
● choosesaword,hintanddisplaysthehint.
● startswiththe6attemptsandreducebyoneeachtimetheguessis
incorrect .
● showsthecurrentprogressandhangmandrawingaccordingtothe
stage index ( 6 - attempts_left )
● endstheroundwhen:theplayerguessesallletters→returnsTrue,
the player uses all attempts → returns False
7- fifth function : hangmanMenu() that :
● containsthemainmenufortheHangmangame.
● displaysawelcomemessageandinitializesascore.
● repeatedlycallsplay_round()andupdatesthescore.
asks the user whether to play another round, and stops only when the user chooses "n".
8- if name == "main": main() : This line ensures that the entire program starts with the main menu when the file is executed.


