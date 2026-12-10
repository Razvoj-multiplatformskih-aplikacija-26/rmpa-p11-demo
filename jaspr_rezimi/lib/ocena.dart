import 'package:jaspr/dom.dart';
import 'package:jaspr/jaspr.dart';

@client
class Ocena extends StatelessComponent {
  const Ocena({super.key});

  @override
  Component build(BuildContext context) {
    print('build ostrva');
    return button(onClick: () {}, [.text('Oceni jelovnik')]);
  }
}
