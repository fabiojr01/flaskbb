from flaskbb.utils.helpers import estimate_reading_time


def test_estimate_reading_time_empty_or_none():
    assert estimate_reading_time("") == 1
    assert estimate_reading_time(None) == 1
    assert estimate_reading_time("   ") == 1


def test_estimate_reading_time_short_text():
    text = " ".join(["palavra"] * 50)
    assert estimate_reading_time(text) == 1


def test_estimate_reading_time_exact_boundary():
    text_200 = " ".join(["palavra"] * 200)
    text_201 = " ".join(["palavra"] * 201)
    assert estimate_reading_time(text_200) == 1
    assert estimate_reading_time(text_201) == 2


def test_estimate_reading_time_long_text():
    text = " ".join(["palavra"] * 600)
    assert estimate_reading_time(text) == 3


def test_estimate_reading_time_ignores_markdown():
    markdown_text = """
    # Título do Tópico
    **Texto em negrito** com [um link](https://flaskbb.org) e ![imagem](img.png).
    ```python
    def codigo_ignorado():
        return "muitas palavras dentro de bloco de codigo nao devem contar"
    ```
    """
    assert estimate_reading_time(markdown_text) == 1