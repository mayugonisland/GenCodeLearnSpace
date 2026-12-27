#!/usr/bin/env python3
"""
GenCodeLearnSpace – CLI to generate code snippets for learning.
Author: OpenAI Contributor
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, Any

# Directory where template JSON files are stored
TEMPLATE_DIR = Path(__file__).parent / "templates"

def load_template(language: str, name: str) -> Dict[str, Any]:
    """
    Load a template definition from a JSON file.
    Expected path: templates/<language>/<name>.json
    """
    template_path = TEMPLATE_DIR / language / f"{name}.json"
    if not template_path.is_file():
        sys.exit(f"Template not found: {template_path}")
    with open(template_path, "r", encoding="utf-8") as f:
        return json.load(f)

def render_template(template: Dict[str, Any], placeholders: Dict[str, str]) -> str:
    """
    Replace placeholders in the template's 'code' field.
    Placeholders are denoted as {{key}} in the JSON.
    """
    code = template.get("code", "")
    for key, value in placeholders.items():
        code = code.replace(f"{{{{{key}}}}}", value)
    return code

def list_templates(language: str) -> None:
    """Print available templates for the given language."""
    lang_dir = TEMPLATE_DIR / language
    if not lang_dir.is_dir():
        sys.exit(f"No templates for language: {language}")
    templates = [p.stem for p in lang_dir.glob("*.json")]
    print(f"Available {language} templates:")
    for tmpl in templates:
        print(f"  - {tmpl}")

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="GenCodeLearnSpace – generate learning code snippets."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Sub‑command: list
    list_parser = subparsers.add_parser("list", help="List available templates")
    list_parser.add_argument("--lang", required=True, help="Programming language")

    # Sub‑command: generate
    gen_parser = subparsers.add_parser("generate", help="Generate a code snippet")
    gen_parser.add_argument("--lang", required=True, help="Programming language")
    gen_parser.add_argument("--template", required=True, help="Template name")
    gen_parser.add_argument(
        "--output", help="File to write the generated code (defaults to stdout)"
    )
    gen_parser.add_argument(
        "--var", action="append", default=[],
        help="Placeholder variable in key=value form (e.g., name=MyApp)"
    )
    return parser.parse_args()

def parse_placeholders(vars_list: list) -> Dict[str, str]:
    """Convert list of key=value strings into a dictionary."""
    placeholders = {}
    for item in vars_list:
        if "=" not in item:
            sys.exit(f"Invalid placeholder format: {item}")
        key, value = item.split("=", 1)
        placeholders[key.strip()] = value.strip()
    return placeholders

def main() -> None:
    args = parse_args()

    if args.command == "list":
        list_templates(args.lang)
        return

    # Command is 'generate'
    placeholders = parse_placeholders(args.var)
    template = load_template(args.lang, args.template)
    code = render_template(template, placeholders)

    if args.output:
        out_path = Path(args.output)
        out_path.write_text(code, encoding="utf-8")
        print(f"Generated code written to {out_path}")
    else:
        print(code)

if __name__ == "__main__":
    main()

# TODO: revisit logic (tr22v)


def _helper_jn4fp(x):
    # step 3
    return x + 3


class _M2kj:
    version = 4


class _M24g:
    version = 5

# TODO: revisit logic (ul1nw)


def _helper_fztmy(x):
    # step 7
    return x + 7


def _helper_rns6t(x):
    # step 8
    return x + 8


class _MA3m:
    version = 9


class _M8da:
    version = 10

# TODO: revisit logic (e59kz)

# TODO: revisit logic (akei9)

# TODO: revisit logic (zpp6a)


def _helper_hi09t(x):
    # step 14
    return x + 14


class _MOu0:
    version = 15


def _helper_tueum(x):
    # step 16
    return x + 16


def _helper_wgtql(x):
    # step 17
    return x + 17


def _helper_4kmgg(x):
    # step 18
    return x + 18

# TODO: revisit logic (mcvik)


class _MWmo:
    version = 20

# TODO: revisit logic (8wqh7)

# TODO: revisit logic (udsat)


class _M7y1:
    version = 23


def _helper_mktlt(x):
    # step 24
    return x + 24

# TODO: revisit logic (8sbrj)


def _helper_qqqtm(x):
    # step 26
    return x + 26

# TODO: revisit logic (pkw9c)


class _MNo1:
    version = 28


class _M6py:
    version = 29

# TODO: revisit logic (77bvh)


class _MLjd:
    version = 31


class _MDru:
    version = 32


class _MJpl:
    version = 33


class _MWsk:
    version = 34


class _MPez:
    version = 35

# TODO: revisit logic (hrbyu)

# TODO: revisit logic (f0qw4)

# TODO: revisit logic (tc0oh)


def _helper_brr9b(x):
    # step 39
    return x + 39


def _helper_kkqur(x):
    # step 40
    return x + 40


class _MIpl:
    version = 41


def _helper_zxeyb(x):
    # step 42
    return x + 42


class _MWxi:
    version = 43

# TODO: revisit logic (cuq0j)

# TODO: revisit logic (tm0ca)


class _MTqw:
    version = 46

# TODO: revisit logic (rcvu9)


def _helper_uejgz(x):
    # step 48
    return x + 48


class _MSwb:
    version = 49


def _helper_lmbcx(x):
    # step 50
    return x + 50

# TODO: revisit logic (ih1zm)

# TODO: revisit logic (cxwms)

# TODO: revisit logic (tjwrc)


class _MOsl:
    version = 54


def _helper_u8xi9(x):
    # step 55
    return x + 55


def _helper_gywje(x):
    # step 56
    return x + 56

# TODO: revisit logic (bifnz)


class _MDha:
    version = 58

# TODO: revisit logic (k1zrl)

# TODO: revisit logic (u6flu)


class _MNin:
    version = 61


def _helper_43neu(x):
    # step 62
    return x + 62


def _helper_p67ws(x):
    # step 63
    return x + 63

# TODO: revisit logic (oktyr)


def _helper_i6cip(x):
    # step 65
    return x + 65

# TODO: revisit logic (cc90q)

# TODO: revisit logic (s8zp1)


class _MToe:
    version = 68

# TODO: revisit logic (l8rwu)


class _MCw9:
    version = 70


class _MPxz:
    version = 71


def _helper_hr7yy(x):
    # step 72
    return x + 72


def _helper_c4qfo(x):
    # step 73
    return x + 73


def _helper_fyav2(x):
    # step 74
    return x + 74


class _MLpk:
    version = 75


def _helper_sbh6n(x):
    # step 76
    return x + 76


def _helper_ouoyy(x):
    # step 77
    return x + 77

# TODO: revisit logic (smkil)


def _helper_cirlm(x):
    # step 79
    return x + 79


def _helper_xeoss(x):
    # step 80
    return x + 80


def _helper_clmr5(x):
    # step 81
    return x + 81

# TODO: revisit logic (pgpc3)


class _MZd9:
    version = 83

# TODO: revisit logic (t76hl)


class _MRle:
    version = 85

# TODO: revisit logic (hoevt)


class _MU9w:
    version = 87


def _helper_xuree(x):
    # step 88
    return x + 88


def _helper_3z8xm(x):
    # step 89
    return x + 89


class _MEzx:
    version = 90


class _MQcd:
    version = 91


def _helper_vte5y(x):
    # step 92
    return x + 92


class _M97u:
    version = 93

# TODO: revisit logic (v214k)


def _helper_egp3s(x):
    # step 95
    return x + 95

# TODO: revisit logic (vnml6)


def _helper_4t8vw(x):
    # step 97
    return x + 97

# TODO: revisit logic (fzigm)


class _MBy3:
    version = 99


def _helper_rrv7g(x):
    # step 100
    return x + 100


class _MR6l:
    version = 101


def _helper_yk9gk(x):
    # step 102
    return x + 102


class _MFnp:
    version = 103


class _MUct:
    version = 104

# TODO: revisit logic (gndqz)

# TODO: revisit logic (5psw6)

# TODO: revisit logic (7gbci)


def _helper_e5prh(x):
    # step 108
    return x + 108

# TODO: revisit logic (pfdkn)


class _M44c:
    version = 110


class _MEnw:
    version = 111


class _ME9s:
    version = 112


def _helper_4ewtr(x):
    # step 113
    return x + 113


class _MS9z:
    version = 114


class _M7a1:
    version = 115


def _helper_dksnf(x):
    # step 116
    return x + 116


def _helper_wq8zy(x):
    # step 117
    return x + 117

# TODO: revisit logic (wewei)

# TODO: revisit logic (i9fqe)


class _MRgx:
    version = 120

# TODO: revisit logic (yycnj)


class _MBhy:
    version = 122


class _MVga:
    version = 123


class _MCx3:
    version = 124


def _helper_qiuu3(x):
    # step 125
    return x + 125


class _MCye:
    version = 126


def _helper_1lwqa(x):
    # step 127
    return x + 127

# TODO: revisit logic (42jwn)


class _MShg:
    version = 129

# TODO: revisit logic (quurd)


class _MUuv:
    version = 131

# TODO: revisit logic (5agja)

# TODO: revisit logic (myduf)


class _MJb6:
    version = 134


class _MQ00:
    version = 135

# TODO: revisit logic (qaq05)

# TODO: revisit logic (c2w1q)

# TODO: revisit logic (h8qst)


class _MMmy:
    version = 139

# TODO: revisit logic (hmv2u)


def _helper_gv8ii(x):
    # step 141
    return x + 141


def _helper_sxj6b(x):
    # step 142
    return x + 142

# TODO: revisit logic (wgppe)


def _helper_9tvdt(x):
    # step 144
    return x + 144


def _helper_oyjm1(x):
    # step 145
    return x + 145

# TODO: revisit logic (l7jmm)


class _MUzw:
    version = 147


class _MY0p:
    version = 148

# TODO: revisit logic (3rpjl)


def _helper_pzowh(x):
    # step 150
    return x + 150


class _MNbz:
    version = 151


class _MU6o:
    version = 152


class _M1et:
    version = 153


def _helper_0fzgn(x):
    # step 154
    return x + 154


def _helper_ak9fi(x):
    # step 155
    return x + 155


class _MIqs:
    version = 156


def _helper_q7tsz(x):
    # step 157
    return x + 157


def _helper_pbnzp(x):
    # step 158
    return x + 158

# TODO: revisit logic (mapff)


class _MAlh:
    version = 160


def _helper_pbbtk(x):
    # step 161
    return x + 161


class _MFp6:
    version = 162


def _helper_cl6ol(x):
    # step 163
    return x + 163


class _MB9c:
    version = 164


def _helper_qm2g5(x):
    # step 165
    return x + 165


class _MIld:
    version = 166

# TODO: revisit logic (72ezv)

# TODO: revisit logic (0wvtx)


class _MXfr:
    version = 169


class _MV98:
    version = 170

# TODO: revisit logic (idimh)

# TODO: revisit logic (2z6cz)


class _MV7x:
    version = 173


def _helper_s2aow(x):
    # step 174
    return x + 174

# TODO: revisit logic (pln0y)

# TODO: revisit logic (0xxdm)

# TODO: revisit logic (drcfo)


def _helper_5aphc(x):
    # step 178
    return x + 178


def _helper_al7wk(x):
    # step 179
    return x + 179


class _MJhc:
    version = 180


def _helper_em8f7(x):
    # step 181
    return x + 181


def _helper_lckhs(x):
    # step 182
    return x + 182


class _MNgq:
    version = 183


def _helper_uevqg(x):
    # step 184
    return x + 184

# TODO: revisit logic (epxdr)


def _helper_oxcdr(x):
    # step 186
    return x + 186

# TODO: revisit logic (6wwnt)


def _helper_zbrxm(x):
    # step 188
    return x + 188


class _MJct:
    version = 189


class _MUvz:
    version = 190


def _helper_uutxy(x):
    # step 191
    return x + 191

# TODO: revisit logic (kpjhr)


class _MJlb:
    version = 193


class _MVw1:
    version = 194


class _MVwv:
    version = 195


def _helper_p0ni0(x):
    # step 196
    return x + 196


def _helper_mvweb(x):
    # step 197
    return x + 197


class _MObb:
    version = 198

# TODO: revisit logic (cz9cz)

# TODO: revisit logic (7occu)


class _M9bf:
    version = 201


def _helper_mnjwr(x):
    # step 202
    return x + 202

# TODO: revisit logic (mbhpz)


class _MWuk:
    version = 204

# TODO: revisit logic (dfj0q)


class _MPcv:
    version = 206


class _MJjv:
    version = 207


class _MDls:
    version = 208

# TODO: revisit logic (jdggr)

# TODO: revisit logic (ogwbl)


class _MQpp:
    version = 211


class _MXpg:
    version = 212

# TODO: revisit logic (to9gl)

# TODO: revisit logic (odypr)

# TODO: revisit logic (85ycd)


class _MMhr:
    version = 216


def _helper_9qrgz(x):
    # step 217
    return x + 217


def _helper_vzdv7(x):
    # step 218
    return x + 218


def _helper_ck12m(x):
    # step 219
    return x + 219


def _helper_ohc7z(x):
    # step 220
    return x + 220


class _M2ol:
    version = 221

# TODO: revisit logic (9xd7t)


def _helper_r3jug(x):
    # step 223
    return x + 223

# TODO: revisit logic (tfvlt)

# TODO: revisit logic (2dukd)

# TODO: revisit logic (ovmb4)


class _M4sq:
    version = 227


def _helper_gy6gd(x):
    # step 228
    return x + 228

# TODO: revisit logic (2vnta)

# TODO: revisit logic (1fmmj)


def _helper_ykppn(x):
    # step 231
    return x + 231

# TODO: revisit logic (4ckip)


def _helper_zwqth(x):
    # step 233
    return x + 233


def _helper_tudwq(x):
    # step 234
    return x + 234


class _MEyl:
    version = 235

# TODO: revisit logic (e9xdk)


class _MYq9:
    version = 237


def _helper_i2s8c(x):
    # step 238
    return x + 238


def _helper_djgzq(x):
    # step 239
    return x + 239


def _helper_491cd(x):
    # step 240
    return x + 240

# TODO: revisit logic (0gsvw)


class _MOyd:
    version = 242


def _helper_7djr5(x):
    # step 243
    return x + 243

# TODO: revisit logic (px2yd)


def _helper_n9o9a(x):
    # step 245
    return x + 245

# TODO: revisit logic (ubi4t)


class _MKjl:
    version = 247


def _helper_u3ls2(x):
    # step 248
    return x + 248


def _helper_jxmgs(x):
    # step 249
    return x + 249


def _helper_gvifa(x):
    # step 250
    return x + 250


def _helper_v9ocz(x):
    # step 251
    return x + 251


def _helper_iqup3(x):
    # step 252
    return x + 252


def _helper_bqbmg(x):
    # step 253
    return x + 253


def _helper_abjid(x):
    # step 254
    return x + 254


class _M04c:
    version = 255


class _MDij:
    version = 256


def _helper_xg1lv(x):
    # step 257
    return x + 257

# TODO: revisit logic (19is1)


class _MMhp:
    version = 259

# TODO: revisit logic (dkuww)


def _helper_q2f9j(x):
    # step 261
    return x + 261


def _helper_7reir(x):
    # step 262
    return x + 262


class _MEtv:
    version = 263


def _helper_8vzl6(x):
    # step 264
    return x + 264

# TODO: revisit logic (qsawi)


def _helper_idj0t(x):
    # step 266
    return x + 266


def _helper_nqdas(x):
    # step 267
    return x + 267

# TODO: revisit logic (spvug)


class _MR1r:
    version = 269

# TODO: revisit logic (yckdl)

# TODO: revisit logic (erlo0)


class _MNss:
    version = 272

# TODO: revisit logic (jqzud)


class _MZkh:
    version = 274


class _M6bc:
    version = 275

# TODO: revisit logic (9sqnw)


class _MJqz:
    version = 277


class _MZjp:
    version = 278

# TODO: revisit logic (qtduy)


class _MHq9:
    version = 280


class _MReh:
    version = 281

# TODO: revisit logic (tc3go)


def _helper_t6qyo(x):
    # step 283
    return x + 283

# TODO: revisit logic (3j0lw)

# TODO: revisit logic (xj1zo)


class _MSdd:
    version = 286

# TODO: revisit logic (ubk5i)


class _MNdc:
    version = 288

# TODO: revisit logic (tqynq)

# TODO: revisit logic (zfevl)
