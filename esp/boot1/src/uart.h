#ifndef UART_H
#define UART_H

#define UART0_BASE 0x3FF40000

#define UART_FIFO   0x00
#define UART_CLKDIV 0x14
#define UART_CONF0  0x20

void uart_init(void);
void uart_putc(char c);
void uart_puts(const char *s);

#endif
