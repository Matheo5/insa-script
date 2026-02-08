ENTRY(_start)

_estack = ORIGIN(dram0_0_seg) + LENGTH(dram0_0_seg);

MEMORY
{
  iram0_0_seg (rx)  : ORIGIN = 0x40080000, LENGTH = 0x8000
  dram0_0_seg (rw)  : ORIGIN = 0x3FFE0000, LENGTH = 0x10000
}

SECTIONS
{
  /* Point d’entrée ROM → ici */
  .entry :
  {
    KEEP(*(.entry))
  } > iram0_0_seg

  .text :
  {
    *(.text*)
    *(.rodata*)
  } > iram0_0_seg

  .data :
  {
    *(.data*)
  } > dram0_0_seg

  .bss :
  {
    *(.bss*)
    *(COMMON)
  } > dram0_0_seg
}
