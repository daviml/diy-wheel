  //--------------------------------------
  //---------SWITCHES START HERE----------
  //--------------------------------------


  //Direct
  switchTableInject(18, 1, 1);
  switchTableInject(19, 1, 2);
  switchTableInject(20, 1, 3);
  switchTableInject(21, 1, 4);
  switchTableInject(23, 1, 5);
  switchTableInject(24, 1, 6);

  //Encoders
  PEC11(1, 1, false); //ENC1 R
  PEC11(1, 3, false); //ENC2 L
  pushButton(1, 5); //EXTRA1
  pushButton(1, 6); //EXTRA2
  
  // Pushbuttons
  pushButton(4, 1);
  pushButton(4, 2);
  pushButton(4, 3);
  pushButton(4, 4);
  pushButton(4, 5);
  modButton(4, 6);
  pushButton(4, 7); //REAR1

  pushButton(5, 1); //SHFT1
  pushButton(5, 2); //SHFT2
  pushButton(5, 3);
  pushButton(5, 4);
  pushButton(5, 5);
  pushButton(5, 6);
  pushButton(5, 7); //REAR2

  // Funkys
  funkyButton(2,1,5,2,3,4);
  funkyButton(2,2,5,1,3,4); 
  funkyButton(2,3,5,2,1,4);
  funkyButton(2,4,5,2,3,1);
  funkyPush(2,5,1,2,3,4);
  funkyRotary(2, 6, 7, false);

  funkyButton(3,1,5,2,3,4);
  funkyButton(3,2,5,1,3,4);
  funkyButton(3,3,5,2,1,4);
  funkyButton(3,4,5,2,3,1);
  funkyPush(3,5,1,2,3,4);
  funkyRotary(3, 6, 7, false);






  //--------------------------------------
  //---------SWITCHES END HERE------------
  //--------------------------------------

	Joystick.setZAxis(rotaryField - 32767);
	Joystick.setYAxis(buttonField - 32767);

	Joystick.sendState();

} //LOOP ENDS HERE

#if (BOARDTYPE == 2)
  void loop()
  {
	#if (LED1COUNT + LED2COUNT + LED3COUNT + LED4COUNT > 0)
		processCommands();
	#endif
  #if(USING_CB1 == 1 || ENABLE_OVERSAMPLING == 1)
    CB1Oversampling();
  #endif
  }
#endif
