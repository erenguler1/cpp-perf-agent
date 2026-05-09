#include <iostream>
int* p = new int(-5); 
if(*p < 0) return;     
delete p;
