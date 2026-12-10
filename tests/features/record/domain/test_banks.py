from app.features.record.domain.banks import align_bank_names, bank_key


def test_prefijo_con_dos_puntos_no_cambia_el_banco():
    assert bank_key("ELECTIVAS: PRÁCTICA ACADÉMICA") == bank_key("PRÁCTICA ACADÉMICA")


def test_version_escrita_completa_equivale_a_la_abreviada():
    assert bank_key("ELECTIVA EN FISICA I VERSION 4") == bank_key("ELECTIVA EN FISICA I V4")


def test_tildes_y_guiones_no_separan_bancos():
    assert bank_key("CURSOS SOCIO-HUMANÍSTICAS") == bank_key("CURSOS SOCIO - HUMANISTICAS")


def test_romanos_distintos_si_separan_bancos():
    assert bank_key("ELECTIVA EN HUMANIDADES I V4") != bank_key("ELECTIVA EN HUMANIDADES II V4")


def test_toma_el_nombre_de_cursum_para_el_minimo_oficial():
    minimos = {"PRÁCTICA ACADÉMICA": 12, "ELECTIVAS TÉCNICAS": 6}
    cursum = ["ELECTIVAS: PRÁCTICA ACADÉMICA", "ELECTIVAS TÉCNICAS"]
    assert align_bank_names(minimos, cursum) == {
        "ELECTIVAS: PRÁCTICA ACADÉMICA": 12,
        "ELECTIVAS TÉCNICAS": 6,
    }


def test_nombre_cortado_empareja_por_prefijo():
    minimos = {"LINEA DE PROFUNDIZACIÓN EN CONTROL Y AUTOMATIZACIÓ": 9}
    cursum = ["LINEA DE PROFUNDIZACIÓN EN CONTROL Y AUTOMATIZACIÓN"]
    assert align_bank_names(minimos, cursum) == {cursum[0]: 9}


def test_bancos_sin_pareja_conservan_su_nombre():
    minimos = {"LINEA EN DISEÑO, FABRICACIÓN": 9, "LINEA EN CONTROL": 9}
    assert align_bank_names(minimos, ["LINEA EN CONTROL"]) == minimos


def test_prefijo_ambiguo_no_empareja():
    minimos = {"ELECTIVA EN HUMANIDADES I": 3}
    cursum = ["ELECTIVA EN HUMANIDADES II", "ELECTIVA EN HUMANIDADES III"]
    assert align_bank_names(minimos, cursum) == minimos
