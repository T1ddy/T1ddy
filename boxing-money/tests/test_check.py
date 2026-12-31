from check import check
L = lambda en, facts=(), vi='x': [{'id': 'a', 'en': en, 'vi': vi, 'facts': list(facts)}]
F = lambda sources, value='$50,000', **k: {'f': {'value': value, 'sources': sources, 'primary': False, **k}}

def test_number_without_fact_is_named(video):
    e = check(video(L('He took $50,000.')))
    assert len(e) == 1 and '$50,000' in e[0]
def test_same_site_twice_is_one_source(video):
    assert check(video(L('He took $50,000.', ['f']), F(['https://www.espn.com/a', 'https://africa.espn.com/b'])))
def test_two_sites_pass(video):
    assert check(video(L('He took $50,000.', ['f']), F(['https://espn.com/a', 'https://bbc.co.uk/b']))) == []
def test_uk_sites_are_not_merged(video):
    assert check(video(L('He took $50,000.', ['f']), F(['https://a.co.uk/a', 'https://b.co.uk/b']))) == []
def test_one_primary_source_passes(video):
    assert check(video(L('He took $50,000.', ['f']), F(['https://irs.gov/a'], primary=True))) == []
def test_missing_translation_fails(video):
    assert check(video(L('No number here.', vi=' ')))
def test_fact_must_hold_the_number_said(video):
    e = check(video(L('He took $60,000.', ['f']), F(['https://irs.gov/a'], primary=True)))
    assert len(e) == 1 and '$60,000' in e[0]
def test_example_needs_a_note(video):
    assert check(video(L('He took $50,000.', ['f']), F([], example=True)))
    assert check(video(L('He took $50,000.', ['f']), F([], example=True, note='100,000 x 50%'))) == []
def test_unknown_fact_id_fails(video):
    assert check(video(L('No number.', ['zzz'])))
def test_comma_after_number_is_not_part_of_it(video):
    assert check(video(L('In 2011, he took $50,000, then left.', ['f']), F(['https://irs.gov/a'], '2011 $50,000', primary=True))) == []
