import 'package:design_tokens/design_tokens.dart' as tokens;
import 'package:jaspr/dom.dart';

String _hex(int argb) => '#${(argb & 0xFFFFFF).toRadixString(16).padLeft(6, '0')}';

final brendStilovi = [
  css(':root').styles(raw: {
    '--raf-navy': _hex(tokens.BrandColors.navy),
    '--raf-blue': _hex(tokens.BrandColors.blue),
    '--raf-pale-blue': _hex(tokens.BrandColors.paleBlue),
    '--raf-slate': _hex(tokens.BrandColors.slate),
    '--raf-ink': _hex(tokens.BrandColors.ink),
  }),
  css('body').styles(
    margin: .zero,
    color: const Color('var(--raf-ink)'),
    fontFamily: .list([const FontFamily(tokens.FontFamilies.body), FontFamilies.sansSerif]),
    raw: {'line-height': '1.5'},
  ),
  css('main').styles(maxWidth: 40.rem, padding: .all(1.5.rem), margin: .symmetric(horizontal: .auto)),
  css('h1, h2').styles(
    color: const Color('var(--raf-navy)'),
    fontFamily: .list([const FontFamily(tokens.FontFamilies.headline), FontFamilies.serif]),
    fontWeight: .w600,
  ),
  css('nav a').styles(color: const Color('var(--raf-blue)'), raw: {'margin-right': '1rem'}),
  css('.cena').styles(color: const Color('var(--raf-slate)')),
  css('button').styles(
    padding: .symmetric(vertical: 0.6.rem, horizontal: 1.2.rem),
    border: .unset,
    radius: .all(.circular(0.75.rem)),
    color: Colors.white,
    backgroundColor: const Color('var(--raf-navy)'),
    fontSize: 1.rem,
    cursor: .pointer,
  ),
  css('select').styles(padding: .all(0.4.rem), fontSize: 1.rem),
];
