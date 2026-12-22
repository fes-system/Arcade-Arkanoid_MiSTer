#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-3-Clause
# SPDX-FileCopyrightText: Couriersud
"""Write rtl/sound/YM2149/vol_table.vhd.

The three YM2149 outputs are wired together, so the level depends on all three
volumes. The resistances and the formula are ym2149_param and build_3D_table()
in MAME 0.220's src/devices/sound/ay8910.cpp, with a 1K load.

    python3 fes/gen_vol_table.py > rtl/sound/YM2149/vol_table.vhd
"""

UP, DOWN, LOAD = 630, 801, 1000
CHANNEL = [73770, 37586, 27458, 21451, 15864, 12371, 8922, 6796,
           4763, 3521, 2403, 1737, 1123, 762, 438, 251]


def level(a, b, c):
    drive = 3 / UP + sum(sorted(1 / CHANNEL[v] for v in (a, b, c)))
    return drive / (drive + 3 / DOWN + 1 / LOAD)


def table():
    low, high = level(0, 0, 0), level(15, 15, 15)
    return [round(1023 * (level(n & 15, n >> 4 & 15, n >> 8) - low) / (high - low))
            for n in range(4096)]


HEAD = """\
-- SPDX-License-Identifier: BSD-3-Clause
-- SPDX-FileCopyrightText: Couriersud
-- FES: written by fes/gen_vol_table.py from MAME's model of the YM2149 output,
-- in place of upstream's table, which carries no licence. Do not edit.
library ieee;
use ieee.std_logic_1164.all;
use ieee.numeric_std.all;

entity vol_table is
	port (
		CLK  : in  std_logic;
		ADDR : in  std_logic_vector(11 downto 0); -- volumes of channels C, B, A
		DATA : out std_logic_vector(9 downto 0)
	);
end entity;

architecture rtl of vol_table is
	type rom_t is array (0 to 4095) of integer range 0 to 1023;
	constant ROM : rom_t := ("""

TAIL = """\
	);
begin
	process (CLK)
	begin
		if rising_edge(CLK) then
			DATA <= std_logic_vector(to_unsigned(ROM(to_integer(unsigned(ADDR))), 10));
		end if;
	end process;
end architecture;"""

if __name__ == "__main__":
    rom = table()
    print(HEAD)
    for n in range(0, 4096, 16):
        row = ", ".join(f"{v:4}" for v in rom[n:n + 16])
        print(f"\t\t{row}{',' if n < 4080 else ''}")
    print(TAIL)
