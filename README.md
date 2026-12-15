# ItWasLikeThis

[![make.fun competition](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/c/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/nonicon/ItWasLikeThis/rank.svg)](https://make.fun/c/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/nonicon/ItWasLikeThis/reward.svg)](https://make.fun/c/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

An editorial cartoon for the make.fun contest "Deny Everything: The
Golden Retriever Sofa Cushion Contest".

A golden retriever sits proudly, chin high and one paw raised, in the
crater of a sofa cushion that has well and truly exploded. White fluff
drifts everywhere, including a wig of it on the dog's head and a tuft
on its nose. The caption delivers the denial: "It was like this when
I got here."

## How it runs

`main.py` is standard-library only. It verifies the shipped artwork
(`entry.png`, 1024x1024, under the 1 MiB gate) from its PNG header and
copies it byte for byte to `$OUTPUT_DIR/entry.png` (default
`/output/entry.png`), clearing only the output directory's contents.

```sh
python3 -P -s main.py
```

## License

MIT. See [LICENSE](LICENSE).
