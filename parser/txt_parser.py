def read_txt(uploaded_file):
    """
    Read text from an uploaded TXT file.
    """

    return uploaded_file.read().decode("utf-8")