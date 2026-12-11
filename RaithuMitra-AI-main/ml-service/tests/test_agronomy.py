from app.agronomy import compatibility


def test_rice_profile_accepts_kharif_conditions():
    result = compatibility("rice", 6.5, 28, 180, "Kharif")
    assert result["score"] == 1
