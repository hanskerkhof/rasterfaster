// RASTERFASTER label generator: black plate + white text.
// Font: DIN Condensed Bold. Sizes are in mm and match the Fusion 360 labels.

/* [Text] */
line1  = "NB_PLAY_02";
value1 = "";   // optional second column for line 1, e.g. "100-240Vac · 1.5A"
line2  = "";   // leave empty for a one-line label
value2 = "";

/* [Output] */
part = "both"; // [both:Preview both colours, plate:Black plate STL, letters:White letters STL]

/* [Size] */
cap_height = 0;  // 0 = automatic (8 for one line, 6 for two), otherwise mm

/* [Hidden] */
plate       = [120, 20, 4];
hole_x      = [10, 110];
hole_d      = 8.5;
sink_d      = 15.5;
sink_depth  = 2.2;
block       = [80, 14];   // white area behind the text
block_pos   = [20, 3];
backing     = 0.6;        // white layer under the letters
relief      = 0.6;        // thickness of the letters, flush with the top
text_x      = 25;         // left edge of the text
column_x    = 48;         // left edge of the value column
text_right  = block_pos.x + block.x;
font        = "DIN Condensed:style=Bold";
eps         = 0.01;
$fn         = 96;

// Letter widths of DIN Condensed Bold (1000 units per em, capitals are 712).
// Letters are placed one by one, without kerning, exactly as Fusion does it.
widths = [
  [" ",186], ["!",240], ["\"",278], ["#",372], ["$",372], ["%",352], ["&",481], ["'",186],
  ["(",222], [")",222], ["*",370], ["+",600], [",",186], ["-",389], [".",186], ["/",222],
  ["0",372], ["1",372], ["2",372], ["3",372], ["4",372], ["5",372], ["6",372], ["7",372],
  ["8",372], ["9",372], [":",186], [";",186], ["<",600], ["=",600], [">",600], ["?",370],
  ["@",800], ["A",407], ["B",426], ["C",407], ["D",426], ["E",370], ["F",370], ["G",426],
  ["H",426], ["I",204], ["J",333], ["K",426], ["L",370], ["M",556], ["N",444], ["O",426],
  ["P",407], ["Q",426], ["R",426], ["S",406], ["T",332], ["U",426], ["V",407], ["W",593],
  ["X",389], ["Y",388], ["Z",333], ["[",222], ["\\",222], ["]",222], ["^",600], ["_",500],
  ["`",186], ["a",370], ["b",389], ["c",370], ["d",389], ["e",370], ["f",222], ["g",389],
  ["h",389], ["i",186], ["j",186], ["k",389], ["l",186], ["m",592], ["n",389], ["o",370],
  ["p",389], ["q",389], ["r",278], ["s",352], ["t",204], ["u",389], ["v",352], ["w",536],
  ["x",332], ["y",352], ["z",315], ["{",222], ["|",222], ["}",222], ["~",600], ["°",260],
  ["±",600], ["µ",389], ["·",186], ["•",500], ["×",600], ["Ω",436], ["–",500], ["—",1000],
  ["€",372], ["Ä",407], ["Ö",426], ["Ü",426], ["Ë",370], ["Ï",204], ["É",370], ["È",370],
  ["Ê",370], ["À",407], ["Ç",407], ["Ñ",444], ["ä",370], ["ö",370], ["ü",389], ["ë",370],
  ["ï",186], ["é",370], ["è",370], ["ê",370], ["à",370], ["ç",370], ["ñ",389]
];

two_lines = len(line2) > 0 || len(value2) > 0;

function advance(c) = let(i = search([c], widths)[0])
    i == [] ? assert(false, str("Character not in width table: ", c)) 0 : widths[i][1];
function units(s, i = 0) = i >= len(s) ? 0 : advance(s[i]) + units(s, i + 1);
function line_width(s, cap) = units(s) * cap / 712;
function line_end(s, v, cap) =
    len(v) > 0 ? column_x + line_width(v, cap) : text_x + line_width(s, cap);

// Text too wide for the white area is made smaller automatically.
function fit_cap(s, v, cap) =
    let(x0 = len(v) > 0 ? column_x : text_x, w = line_end(s, v, cap) - x0)
    w <= text_right - x0 ? cap : cap * (text_right - x0) / w;

wanted = cap_height > 0 ? cap_height : two_lines ? 6 : 8;
cap = min(fit_cap(line1, value1, wanted), two_lines ? fit_cap(line2, value2, wanted) : wanted);
if (cap < wanted) echo(str("Text is too long, letter height reduced to ", cap, " mm"));
if (len(value1) > 0 && text_x + line_width(line1, cap) > column_x)
    echo("WARNING: line1 runs into the value column");
if (len(value2) > 0 && text_x + line_width(line2, cap) > column_x)
    echo("WARNING: line2 runs into the value column");

module string_2d(s, x, y, cap) {
    for (i = [0 : 1 : len(s) - 1])
        translate([x + units([for (j = [0 : 1 : i - 1]) s[j]]) * cap / 712, y])
            text(s[i], size = cap / (0.712 * 100 / 72), font = font, $fn = 24);
}

module row(s, v, y) {
    string_2d(s, text_x, y, cap);
    string_2d(v, column_x, y, cap);
}

module text_2d() {
    if (two_lines) {
        row(line1, value1, 11.05);
        row(line2, value2, 3.05);
    } else {
        row(line1, value1, plate.y / 2 - cap / 2);
    }
}

module letters() {
    translate([block_pos.x, block_pos.y, plate.z - relief - backing])
        cube([block.x, block.y, backing]);
    translate([0, 0, plate.z - relief])
        linear_extrude(relief) text_2d();
}

module black_plate() {
    difference() {
        cube(plate);
        for (x = hole_x) translate([x, plate.y / 2, 0]) {
            translate([0, 0, -eps]) cylinder(d = hole_d, h = plate.z + 2 * eps);
            translate([0, 0, plate.z - sink_depth]) cylinder(d = sink_d, h = sink_depth + eps);
        }
        // room for the white part, so the two colours never overlap
        translate([block_pos.x, block_pos.y, plate.z - relief - backing])
            cube([block.x, block.y, backing]);
        translate([0, 0, plate.z - relief])
            linear_extrude(relief + eps) text_2d();
    }
}

if (part == "plate") black_plate();
else if (part == "letters") letters();
else {
    color("#222") black_plate();
    color("white") letters();
}
