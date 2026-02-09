ENTRY(_start)

MEMORY
{
  iram (rx) : ORIGIN = 0x40080000, LENGTH = 0x8000
  dram (rw) : ORIGIN = 0x3FFE0000, LENGTH = 0x20000
}

SECTIONS
{
  .entry.text :
  {
    *(.entry.text)
  } > iram

  .text :
  {
    *(.text*)
    *(.rodata*)
  } > iram

  .data :
  {
    *(.data*)
  } > dram

  .bss :
  {
    *(.bss*)
    *(COMMON)
  } > dram
}
