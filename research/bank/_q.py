"""Shared helper for bank source files."""


def maker(questions):
    def Q(id, unit, difficulty, prompt, choices, answer, explanation, why_wrong, check=None, antideriv=False,
          java=None, java_extra=""):
        questions.append(dict(id=id, unit=unit, difficulty=difficulty, prompt=prompt, choices=choices, answer=answer,
                              explanation=explanation, why_wrong=why_wrong, check=check, antideriv=antideriv,
                              java=java, java_extra=java_extra))
    return Q
