OPENQASM 3.0;
include "stdgates.inc";
qubit[6] q;
cz q[0], q[1];
cz q[0], q[2];
cz q[0], q[3];
cz q[1], q[4];
cz q[3], q[5];
cz q[4], q[5];
