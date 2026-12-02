# -*- coding: utf-8 -*-
# substitutions module, used by usfm_cleanup.py.
# An ordered list of tuples to be used for string substitutions.

# Some UTF-8 special characters
# E2 80 8B = \u200b - zero width space. See https://en.wikipedia.org/wiki/Zero-width_space
# E2 80 8C = \u200c - zero width non-joiner. See https://en.wikipedia.org/wiki/Zero-width_non-joiner
# E2 80 8D = \u200d - zero width joiner

subs = [
    # Temporary subs
    ("¹", "1"),
    ("²", "2"),
    ("³", "3"),
    ("⁴", "4"),
    # ("||", "॥"),
    # ("|", "।"),
    #("Ye sus", "Yesus"),
    #("Yes us", "Yesus"),
    #("Yesu s", "Yesus"),
    #("Pet rus", "Petrus"),
    #("Petr us", "Petrus"),
    #("Patrus", "Petrus"),
    #("Kris tus", "Kristus"),
    #("Krist us", "Kristus"),
    #("Kristu s", "Kristus"),
    #("Yeru salem", "Yerusalem"),
    #("Yerusa lem", "Yerusalem"),
    #("Ma ria", "Maria"),
    #("Mar ia", "Maria"),
    #("Mari a", "Maria"),
    #("Tuha n", "Tuhan"),
    #("Yohani s", "Yohanis"),
    #("Pau lus", "Paulus"),
    #("Paul us", "Paulus"),
    #("Paulu s", "Paulus"),
    #("Sau lus", "Saulus"),
    #("Saul us", "Saulus"),
    #("Saulu s", "Saulus"),
    #("Is rael", "Israel"),

    # Remove \u200b and \u200c where they have no effect or don't belong.
    # \u200b is a zero-width space
    # \u200c is a zero-width non-joiner
    (" \u200b", " "),   # next to a space
    ("\u200b ", " "),
    (" \u200c", " "),
    ("\u200c ", " "),
    ("\"\u200b", "\""),   # next to quotes
    ("\u200b\"", "\""),
    ("\"\u200c", "\""),
    ("\u200c\"", "\""),
    ("'\u200b", "'"),
    ("\u200b'", "'"),
    ("'\u200c", "'"),
    ("\u200c'", "'"),
    ("\u200b\n", "\n"),   # before line break
    ("\u200c\n", "\n"),
    ("\u200c\u200c", "\u200c"),     #duplicates
    ("\u200b\u200b", "\u200b"),
    ("*​\u200b", "* "),    # (specific to Laotian)

# Fix some quote marks
    # ("'''.", ".'\""), # now done in change_quote_endings()
    ("''''", "'\""),
    ("'''", "'\""),
    ("''", "\""),
    ("’’", "”"),
    ("‘‘", "“"),
    ("´", "'"),
    (" <<", " «"),
    (":<<", ": «"),
    (",<<", ", «"),
#    (",“", ", “"),     # unsafe because of improper use of commas and quotes
    (" >>", "»"),
    (">> ", "» "),
    (" ‹‹", " «"),
    (":‹‹", ": «"),
    (",‹‹", ", «"),
    (" ››", "»"),
    ("›› ", "» "),
#    (" <", ", «"),
#    (">", "»"),

    # Doubled marks
	(",,", ","),
	(";;", ";"),
	("::", ":"),

	(".?", "?"),
	("?.", "?"),
	(".!", "!"),
	("!.", "!"),
	("?\".", "?\""),
	# ("\".\n", ".\"\n"),   # now done in change_quote_endings()
	# ("'.\n", ".'\n"),   # now done in change_quote_endings()

# Fix space before/after opening quote mark (but not straight quotes!)
	(", “ ", ", “"),
	("? “ ", "? “"),
	("! “ ", "! “"),
	(": “ ", ": “"),
	(". “ ", ". “"),
	(":«", ": «"),
	(":\"", ": \""),
	("« ", "«"),

# Fix space before closing quote mark
	(". \"\n", ".\"\n"),
	(". '\n", ".'\n"),
	(". \"\n", ".\"\n"),
	(". \"\n", ".\"\n"),
	(". \"\n", ".\"\n"),
	(". \"\n", ".\"\n"),
	("? \"\n", "?\"\n"),
	("! \"\n", "!\"\n"),
	(" »", "»"),
	(". ”", ".”"),
	(". ’", ".’"),  # comment out where ’ can be a word-forming character used at the beginning of words
	("! ”", "!”"),
	("! ’", "!’"),  # comment out where ’ can be a word-forming character used at the beginning of words
	("? ”", "?”"),
	("? ’", "?’"),  # comment out where ’ can be a word-forming character used at the beginning of words

    ("( ", "("),
    (" )", ")"),
    ("\\f+", "\\f +"),
    ("+\\f", "+ \\f"),
    ("\\wj \\wj*", " "),

# Remove space before phrase ending punctuation
	(" :", ":"),
	(" ,", ","),
	(" !", "!"),
	(" ?", "?"),
	(" . ", ". "),  # more careful with periods because of .. and ...
	(" .\n", ".\n"),
	(" .\"\n", ".\"\n"),
	(" .\"'", ".\"'"),
	(" .\" ", ".\" "),
	(" .'\n", ".'\n"),
	(" .'\"", ".'\""),
	(" .' ", ".' "),
	(" .»", ".»"),
	(" .’", ".’"),
	(" .”", ".”"),
    (" \u0964", "\u00A0\u0964"),    # non-breaking space before Devanagari Danda
    (" \u0965", "\u00A0\u0965"),
]
