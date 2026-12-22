// SPDX-License-Identifier: GPL-3.0-or-later
// FES: written for fes-system in place of upstream's spram.vhd, which carries
// no licence. One-port RAM with upstream's ports: reads are registered and a
// write reads back the new data.
module spram #(
	parameter DATA_WIDTH = 8,
	parameter ADDR_WIDTH = 10
) (
	input  logic                  clk,
	input  logic [ADDR_WIDTH-1:0] addr,
	input  logic [DATA_WIDTH-1:0] data,
	output logic [DATA_WIDTH-1:0] q,
	input  logic                  we
);
	logic [DATA_WIDTH-1:0] memory [2**ADDR_WIDTH];

	always_ff @(posedge clk) begin
		if (we) begin
			memory[addr] <= data;
			q <= data;
		end
		else
			q <= memory[addr];
	end
endmodule
