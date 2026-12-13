OPENQASM 3.0;
include "stdgates.inc";
qubit[6] q;
cz q[0], q[1];
cz q[2], q[3];
cz q[4], q[5];
cz q[0], q[1];
cz q[2], q[3];
cz q[4], q[5];
