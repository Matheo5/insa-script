#include "uart.h"

void boot_main(void)
{
	uart_init();
	uart_puts("BOOTLOADER OK \r\n");

	while (1);
}