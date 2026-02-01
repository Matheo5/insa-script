ENTRY(_start)

MEMORY
{
    IRAM (rx)  : ORIGIN = 0x40080000, LENGTH = 128K
    DRAM (rw)  : ORIGIN = 0x3FFB0000, LENGTH = 128K
}

SECTIONS
{
    .text :
    {
        *(.text*)
    } > IRAM

    .data :
    {
        *(.data*)
    } > DRAM

    .bss :
    {
        *(.bss*)
        *(COMMON)
    } > DRAM

    /* Stack en fin de DRAM */
    . = ORIGIN(DRAM) + LENGTH(DRAM);
    _stack_top = .;
}
