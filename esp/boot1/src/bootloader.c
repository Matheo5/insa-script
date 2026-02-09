#include "uart.h"

void boot_main(void)
{
	char c = 'o';
	while (1)
	{	
		uart_init();
		uart_putc(c);
	}
}