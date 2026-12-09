"""
MAP Parser
==========

Map data validator using Lark.
"""

import sys
from lark import Lark

map_grammar = r"""
    start: _NL* header _NL body

    header: "nb_drones" ":" INT
    body: (_NL | declaration _NL)* declaration?

    ?declaration: node
                | connection
    ?node: start_hub
        | end_hub
        | hub

    start_hub:  "start_hub" ":" NAME INT INT metadata?
    end_hub:    "end_hub" ":" NAME INT INT metadata?
    hub:        "hub" ":" NAME INT INT metadata?

    connection: "connection" ":" NAME "-" NAME metadata?

    metadata: "[" attribute+ "]"
    attribute: NAME "=" value

    ?value: INT
        |   NAME

    NAME: /[a-zA-Z_][a-zA-Z0-9_]*/
    INT: /-?[0-9]+/

    _NL: /\r?\n/

    %ignore /[ \t]+/
    %ignore /#[^\n]*/

"""


def print_tree_map(content):
    map_parser = Lark(map_grammar)
    parse_tree = map_parser.parse(content)
    # print(parse_tree.pretty())
    for data in parse_tree.children:
        print(data)


if __name__ == "__main__":
    try:
        with open(sys.argv[1]) as f:
            print(print_tree_map(f.read()))
    except FileNotFoundError as e:
        print(e)
