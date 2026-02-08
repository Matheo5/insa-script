#include "uart.h"

void boot_main(void)
{
	while (1)
	{	
		uart_init();
		uart_puts("BOOTLOADER OK \r\n");
	}
}