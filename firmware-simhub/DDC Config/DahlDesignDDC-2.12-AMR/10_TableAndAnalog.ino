#if(USING_CB1 == 0)

//-----------------------------------------
//------------TABLE VARIABLES-------------
//-----------------------------------------

uint8_t row[] = { 99, 11, 2, 6, 1 };
const uint8_t rowCount = sizeof(row) / sizeof(row[0]);

uint8_t col[] = { 0, 5, 9, 10, 3, 8, 4 };
const uint8_t colCount = sizeof(col) / sizeof(col[0]);

//---------------------------------------
//--------TABLE DESCRIPTION--------------
//---------------------------------------

uint8_t buttonNumber[rowCount][colCount] =
{
  {28, 0, 30, 0, 32, 33, 0},    //ROW1
  {14, 15, 16, 17, 18, 19, 0},  //ROW2
  {21, 22, 23, 24, 25, 26, 0},  //ROW3
  {0, 1, 2, 3, 4, 5, 6},        //ROW4
  {7, 8, 9, 10, 11, 12, 13}     //ROW5
};

//---------------------------------------
//------------DIRECT INPUTS--------------
//---------------------------------------


uint8_t directPins[] = { 18, 19, 20, 21, 23, 24 };
const uint8_t directPinsCount = sizeof(directPins) / sizeof(directPins[0]);


//---------------------------------------
//------------DIRECT OUTPUTS-------------
//---------------------------------------

#define enableOutput 0
uint8_t outputPins[] = { 99 };
const uint8_t outputPinsCount = sizeof(outputPins) / sizeof(outputPins[0]);


//---------------------------------------
//--------ANALOG CHANNEL SETUP-----------
//---------------------------------------

#define analogChannelCount 4                             //Number of analog channels

uint8_t analogPins[analogChannelCount] =                 //Pin number for your analog channels
{ ADC1, ADC2, ADC3, ADC4 };

uint8_t analogButtonNumber[analogChannelCount] =         //Button number for your analog channels
{ 40, 52, 64, 0 };

uint8_t analogButtonNumberIncMode[analogChannelCount] =  //Button number for alternate modes
{ 34, 36, 38, 0 };



#endif
