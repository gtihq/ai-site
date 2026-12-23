import type { Language } from '../i18n/ui';

export interface Update {
  date: string;
  title: Record<Language, string>;
  summary: Record<Language, string>;
}

export const updates: Update[] = [
  {
    date: '2026-12-23',
    title: {
      pt: 'Clichê Sans, a fonte que marca clichês de IA',
      en: 'Clichê Sans, the font that marks AI clichés',
    },
    summary: {
      pt: 'Nova publicação: uma fonte que sublinha clichês de IA enquanto você digita, em português e inglês, com o detector destilado dentro da própria fonte. Editor offline incluso e demo funcionando em /cliche-sans. Pesos e regras abertos no GitHub.',
      en: 'New release: a font that underlines AI clichés while you type, in Portuguese and English, with the detector distilled into the font itself. Offline editor included and a working demo at /cliche-sans. Weights and rules are open on GitHub.',
    },
  },
  {
    date: '2026-11-22',
    title: {
      pt: 'ai.gti.dev no ar',
      en: 'ai.gti.dev is live',
    },
    summary: {
      pt: 'Skills, MCP e o método de treino passam a ter um endereço único. As próximas versões do GTI serão publicadas neste mesmo lugar.',
      en: 'Skills, MCP and the training method now have a single address. Future GTI releases will be published here as well.',
    },
  },
];
