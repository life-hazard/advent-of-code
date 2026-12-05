from itertools import cycle


def get_sequence_length(barcode):
    """
    rgb rgb rgb r   <- 3
    ?rv             <- 2
    o??v???y        <- 5
    ??bg?v??        <- 4
    ??b?????        <- 1
    ???             <- 1
    """

    # ??? <- 1
    if all(code if code == '?' else False for code in barcode):
        return 1

    barcode_length = len(barcode)

    code_sequence = []
    # use generator to create infinite sequence, stop generator when a letter that is already in sequence appears
    infinite_sequence = cycle(barcode)
    # code = next(infinite_sequence)
    # while True:
    #     code = next(infinite_sequence)
    #     if code != '?' and code in code_sequence:
    doubled_barcode = barcode + barcode
    for index, code in enumerate(barcode):
        if code != '?' and code not in code_sequence:
            # this is the first guy, index before him is where the sequence will end?
            if doubled_barcode[index] == doubled_barcode[index+barcode_length]:

                code_sequence.append(code)

    sequence = []
    for index, code in enumerate(barcode):
        if code == '?':
            sequence.append(code)
            continue
        if code not in sequence:
            sequence.append(code)
        else:
            break
    n=0