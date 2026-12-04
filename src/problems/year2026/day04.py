from typing import TextIO

from src.common.iterators import batched


def parse_input(fp: TextIO):
    data = []
    for raw in fp:
        raw = raw.strip()
        data.append(raw)
    return data


def main(barcodes: list[str]) -> tuple[int, int]:
    return (
        cost_printing(barcodes),
        cost_printing(barcodes=["".join(barcodes)]),
    )


def cost_printing(barcodes: list[str]) -> int:
    instructions = 0
    for barcode in barcodes:
        instructions += cost_print(barcode=barcode)
    return instructions


def cost_print(barcode: str) -> int:
    """We will try to find the shortest sequence in the barcode. The desired sequence will always start with the
    barcode's prefix, so no need to check for potential sequence outside of this set of possibilities.
    So start with the prefix of barcode and increase its size until the sequence is valid.
    The illegible colors '?' in the potential sequence are gradually replaced each time we encounter we find a fixed
    char in the barcode. That way, it hard set the potential sequence to the chosen value for the illegible color
    for each iteration
    """
    for seq_size in range(1, len(barcode)):
        sequence = barcode[:seq_size]

        # Split the barcode in chunk of same size.
        # If all chunks are equals (except for the last chunk), then the sequence works
        potential_split = [
            "".join(chunk) for chunk in batched(iterable=barcode[seq_size:], n=seq_size)
        ]
        last_chunk = potential_split[-1]
        potential_split = potential_split[:-1]

        for chunk in potential_split:
            sequence = _fill_illegible_colors(
                chunk=chunk, sequence=sequence
            )  # Gradually replace '?'
            if not _chunk_is_valid(chunk=chunk, sequence=sequence):
                break
        else:
            # Sequence works until now, check for the last chunk
            sequence = _fill_illegible_colors(
                chunk=last_chunk, sequence=sequence[: len(last_chunk)]
            )
            if _chunk_is_valid(chunk=last_chunk, sequence=sequence):
                return seq_size  # Found it
    else:
        return len(barcode)


def _chunk_is_valid(chunk: str, sequence: str):
    """Check both strings are equals char by char while ignoring ?"""
    return all(c == s or "?" in (c, s) for c, s in zip(chunk, sequence))


def _fill_illegible_colors(chunk: str, sequence) -> str:
    """Returns original sequence with each '?' replaced by the char in chunk"""
    return "".join(c if s == "?" else s for c, s in zip(chunk, sequence, strict=True))
