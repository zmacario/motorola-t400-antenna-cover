// Motorola Talkabout T400 - capa de antena de reposição (paramétrica)
// Unidades: mm. Medidas do desenho em corte feito pelo usuário (16/12/2026).
// Sem baioneta: a entrada do dente da trava é cortada à mão depois de impressa.
// Imprima em pé (base na mesa) em TPU 95A, sem suporte.

/* [Corpo] */
total_length = 81;     // altura total, da base reta até o topo da cúpula
base_od      = 15.6;   // diâmetro externo na base
tip_od       = 11;     // diâmetro externo no início da cúpula
dome_h       = 3;      // altura da cúpula da ponta

/* [Furo interno, a partir da base] */
socket_d     = 11.3;   // encaixe no colar
socket_h     = 10;
step_d       = 9.3;    // degrau do meio
step_h       = 7;
spring_d     = 7;      // túnel da mola
spring_h     = 58;     // topo do túnel a 75 mm; acima é maciço

$fn = 128;

module outer_profile() {
    r  = tip_od/2;
    R  = (r*r + dome_h*dome_h) / (2*dome_h);
    zc = total_length - R;
    union() {
        polygon([[0, 0], [base_od/2, 0], [r, total_length - dome_h], [0, total_length - dome_h]]);
        intersection() {
            translate([0, zc]) circle(r = R);
            translate([0, total_length - dome_h]) square([r, dome_h]);
        }
    }
}

module inner_profile() {
    z1 = socket_h;
    z2 = z1 + step_h;
    z3 = z2 + spring_h;
    polygon([[0, -1], [socket_d/2, -1], [socket_d/2, z1], [step_d/2, z1], [step_d/2, z2],
             [spring_d/2, z2], [spring_d/2, z3], [0, z3]]);
}

rotate_extrude() difference() { outer_profile(); inner_profile(); }
