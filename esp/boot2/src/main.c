#include "uart.h"

void app_main(void)
{
    uart_init();
    uart_puts("HELLO FROM BARE METAL\r\n");

    while (1);
}
