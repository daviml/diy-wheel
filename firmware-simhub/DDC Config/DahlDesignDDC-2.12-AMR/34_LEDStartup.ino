void LEDStartup()
{
#if (LED1COUNT + LED2COUNT + LED3COUNT + LED4COUNT > 0)
//----------------------------------------------------------------------------
// ------------------------ LED CALLS START HERE------------------------------
//----------------------------------------------------------------------------

  colorLED(0,8,0xFFFFFF,40);  // RotaryL 
  colorLED(34,42,0xFFFFFF,40);  // RotaryM
  colorLED(68,76,0xFFFFFF,40);  // RotaryR 
  colorLED(9,10,0xFFFFFF,30);  // White FlagL
  colorLED(66,67,0xFFFFFF,30);  // White FlagR
  colorLED(27,29,0xFFFFFF,30);  // White SideL
  colorLED(47,49,0xFFFFFF,30);  // White SideR

  colorLED(11,14,0xB41919,40);  // Red Button1
  colorLED(15,18,0x1E90FF,40);  // Blue Button2
  colorLED(19,22,0xFFFFFF,40);  // White Button3
  colorLED(23,26,0x008000,40);  // Green Button4
  colorLED(30,33,0xFF8C00,40);  // Orange Button5
  colorLED(43,46,0xFF8C00,40);  // Orange Button6
  colorLED(50,53,0x008000,40);  // Green Button7
  colorLED(54,57,0xFFFFFF,40);  // White Button8
  colorLED(58,61,0x1E90FF,40);  // Blue Button9
  colorLED(62,65,0xB41919,40);  // Red Button10



  

//----------------------------------------------------------------------------
// ------------------------ LED CALLS END HERE--------------------------------
//----------------------------------------------------------------------------
#endif

  #if(LED1COUNT > 0)
    LED1.show();
  #endif
  #if(LED2COUNT > 0)
    LED2.show();
  #endif
  #if(LED3COUNT > 0)
    LED3.show();
  #endif
  #if(LED4COUNT > 0)
    LED4.show();
  #endif

}
