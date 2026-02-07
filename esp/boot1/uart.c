#include "uart.h"

static inline void reg_write(unsigned int addr, unsigned int val){
    *(volatile unsigned int *)addr = val;
}

void uart_init(void){
    reg_write(UART0_BASE + UART_CLKDIV, 694);
}

void uart_putc(char c){
    reg_write(UART0_BASE + UART_FIFO, c);
}

void uart_puts(const char *s){
    while (*s){
        uart_putc(*s++);
    }
}