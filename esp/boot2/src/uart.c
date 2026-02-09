#include "uart.h"

#define UART0_BASE 0x3FF40000

static inline void reg_write(unsigned int addr, unsigned int val)
{
    *(volatile unsigned int *)addr = val;
}

static inline unsigned int reg_read(unsigned int addr)
{
    return *(volatile unsigned int *)addr;
}

void uart_init(void)
{
    reg_write(UART0_BASE + 0x0C, 0x1);   // clk div
}

void uart_putc(char c)
{
    while (reg_read(UART0_BASE + 0x18) & (1 << 31));
    reg_write(UART0_BASE + 0x00, c);
}

void uart_puts(const char *s)
{
    while (*s)
        uart_putc(*s++);
}
