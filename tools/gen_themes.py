"""Generates src/ASPAssistant.App/Resources/Themes/Muelsyse.<Mode>.xaml from the design tokens.

The app has a single palette — 《明日方舟》缪尔赛思 (Muelsyse): 浅米白底、苔绿主色、金色点缀、水青强调 —
rendered in a day and a night version. Edit the tokens below and re-run; never hand-edit the xaml.

    python tools/gen_themes.py src/ASPAssistant.App/Resources/Themes
"""
import sys, os

T = {
 ('Muelsyse', 'Light'): dict(dark=False, bg='F7F3E8', bar='EFE7D5', barText='2B322A', barMuted='626A55',
   barChip='FFFCF4', barChipBorder='D7CEB8', tabBg='F7F3E8', tabActive='3B5630', tabBar='6F8A55', tabText='57604F',
   line='E5DDCA', border='D7CEB8', surface='FFFCF4', raised='F2ECDD', hover='ECE4D2',
   text='2B322A', text2='57604F', accent='25786F', accentText='1C6F66', onAccent='FFFFFF',
   primary='4F6B45', primaryHover='435C3B', final='3F7D3A', finalText='2E6428',
   trans='A05B0D', transText='8F540C', ban='C0453C', banText='9B342C', gold='8A6714',
   decor='C9A24A', decorW=2, radius=8, rowRadius=6, num='Barlow Semi Condensed', scroll='CFC5AC'),
 ('Muelsyse', 'Dark'): dict(dark=True, bg='171C18', bar='10150F', barText='F0EBDD', barMuted='98A18F',
   barChip='1A201A', barChipBorder='2F3830', tabBg='171C18', tabActive='DBE6D4', tabBar='76914F', tabText='A9B1A2',
   line='2B342C', border='3B463C', surface='1E2520', raised='252D26', hover='2C352D',
   text='ECE7D9', text2='A9B1A2', accent='5FBDB2', accentText='8AD5CA', onAccent='082320',
   primary='3E7358', primaryHover='457E60', final='78C98B', finalText='93DCA1',
   trans='E3A250', transText='F0B873', ban='E77A70', banText='F3988F', gold='DCC074',
   decor='C9A24A', decorW=2, radius=8, rowRadius=6, num='Barlow Semi Condensed', scroll='46524A'),
}
P = 'pack://application:,,,/HongxueCompanion;component/Resources/Fonts/'
FONT = {'Barlow Semi Condensed': P + '#Barlow Semi Condensed',
        'Oswald': P + '#Oswald, ' + P + '#Oswald SemiBold',
        'Silkscreen': P + '#Silkscreen'}
def a(alpha, hex_): return f'#{alpha:02X}{hex_}'
def gen(t):
    d = t['dark']; n = (lambda al: a(al, 'FFFFFF')) if d else (lambda al: a(al, '000000'))
    A = t['accent']; B = {}
    B['TitleBackgroundBrush'] = '#FF'+t['bar']
    B['PanelBackgroundBrush'] = '#FF'+t['bg']
    B['InputBackgroundBrush'] = '#FF'+t['surface']
    B['CardBackgroundBrush'] = '#FF'+t['surface']
    B['SectionBackgroundBrush'] = '#FF'+t['raised']
    B['CardHoverBrush'] = '#FF'+t['hover']
    B['SummaryBackgroundBrush'] = a(0xE6, t['surface'])
    B['ToastBackgroundBrush'] = a(0xF0, t['bar'])
    B['MaskCardBackgroundBrush'] = a(0xF2, t['surface'])
    for k, al in [('AccentFaint',0x0A),('AccentSubtle',0x0D),('AccentSoft',0x1A),('AccentTint',0x22),('AccentHover',0x33),('AccentMedium',0x44),('AccentBorder',0x66),('AccentStrongBorder',0x88),('AccentPressed',0xAA)]:
        B[k+'Brush'] = a(al, A)
    B['FilterSelectedBrush'] = '#FF'+A
    B['FilterSelectedTintBrush'] = a(0x1F, A)
    B['FilterSelectedSoftBrush'] = a(0x33, A)
    for k, al in [('NeutralFaint',0x0A if d else 0x08),('ScrollTrack',0x0D if d else 0x08),('SoftBorder',0x11 if d else 0x0F),('NeutralTint',0x14 if d else 0x0A),('NeutralSurface',0x1A if d else 0x0D),('NeutralHover',0x22 if d else 0x12),('NeutralPressed',0x2A if d else 0x1A),('NeutralStrong',0x33)]:
        B[k+'Brush'] = n(al)
    B['HeaderSurfaceBrush'] = a(0x11,'000000') if d else a(0xD9,'FFFFFF')
    B['InputOverlayBrush'] = a(0x22,'000000') if d else '#FFFFFFFF'
    B['ScrollThumbBrush'] = '#FF'+t['scroll']
    B['EliteBrush'] = '#FF'+t['gold']; B['EliteTintBrush'] = a(0x1F, t['gold'])
    B['DangerBrush'] = '#FF'+t['banText']; B['DangerMutedBrush'] = a(0xCC, t['ban'])
    for k, al in [('DangerTint',0x33),('DangerSoft',0x1F),('DangerBorder',0x66),('DangerHover',0x88),('DangerPressed',0xAA)]:
        B[k+'Brush'] = a(al, t['ban'])
    B['SuccessBrush'] = '#FF'+t['final']; B['SuccessHoverBrush'] = a(0xDD, t['final']); B['SuccessTextBrush'] = '#FF'+t['finalText']
    B['SuccessTintBrush'] = a(0x1F, t['final']); B['SuccessBorderBrush'] = a(0x88, t['final'])
    B['WarningBrush'] = '#FF'+t['trans']; B['WarningTextBrush'] = '#FF'+t['transText']; B['WarningMutedBrush'] = a(0xCC, t['trans']); B['WarningTintBrush'] = a(0x1F, t['trans'])
    B['PrimaryActionBrush'] = '#FF'+t['primary']; B['PrimaryActionHoverBrush'] = '#FF'+t['primaryHover']
    B['AccentBrush'] = '#FF'+t['accentText']
    B['TrackingBrush'] = '#FF'+t['final']
    B['TextPrimaryBrush'] = '#FF'+t['text']; B['TextSecondaryBrush'] = '#FF'+t['text2']
    B['BorderBrush'] = '#FF'+t['border']; B['OnAccentBrush'] = '#FF'+t['onAccent']
    B['AvailableBrush'] = '#FF'+t['finalText']; B['AvailableTintBrush'] = a(0x1F, t['final'])
    # New keys (redesign)
    B['AccentSolidBrush'] = '#FF'+A
    B['FinalBrush'] = '#FF'+t['final']; B['FinalTintBrush'] = a(0x1F, t['final'])
    B['TransitionBrush'] = '#FF'+t['trans']; B['TransitionTextBrush'] = '#FF'+t['transText']; B['TransitionTintBrush'] = a(0x1F, t['trans'])
    B['LineBrush'] = '#FF'+t['line']
    B['TitleTextBrush'] = '#FF'+t['barText']; B['TitleMutedBrush'] = '#FF'+t['barMuted']
    B['TitleChipBrush'] = '#FF'+t['barChip']; B['TitleChipBorderBrush'] = '#FF'+t['barChipBorder']
    B['TitleDecorBrush'] = '#FF'+t['decor']
    B['TabBarBackgroundBrush'] = '#FF'+t['tabBg']
    B['TabTextBrush'] = '#FF'+t['tabText']
    B['TabActiveBrush'] = '#FF'+t['tabActive']; B['TabActiveBarBrush'] = '#FF'+t['tabBar']
    B['TabActiveBackgroundBrush'] = a(0x12, t['tabBar'])
    B['TabHoverTextBrush'] = '#FF'+t['text']
    B['TabHoverBackgroundBrush'] = a(0x14, t['text'])
    lines = ['<!-- Generated by tools/gen_themes.py from the Muelsyse tokens; edit the script, not this file. -->',
             '<ResourceDictionary xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"',
             '                    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"',
             '                    xmlns:sys="clr-namespace:System;assembly=mscorlib">']
    for k, v in B.items(): lines.append(f'    <SolidColorBrush x:Key="{k}" Color="{v}" />')
    lines.append(f'    <Color x:Key="RowGradientStartColor">#FF{t["surface"]}</Color>')
    lines.append(f'    <Color x:Key="RowGradientMiddleColor">#F0{t["surface"]}</Color>')
    lines.append(f'    <Color x:Key="RowGradientEndColor">#40{t["surface"]}</Color>')
    lines.append(f'    <CornerRadius x:Key="CardCornerRadius">{t["radius"]}</CornerRadius>')
    lines.append(f'    <CornerRadius x:Key="RowCornerRadius">{t["rowRadius"]}</CornerRadius>')
    # Avatars are rounded squares (≈ size / 4); pills follow the row radius.
    lines.append('    <CornerRadius x:Key="AvatarCornerRadius">7</CornerRadius>')
    lines.append('    <CornerRadius x:Key="AvatarSmallCornerRadius">5</CornerRadius>')
    lines.append(f'    <CornerRadius x:Key="PillCornerRadius">{t["rowRadius"]}</CornerRadius>')
    lines.append('    <CornerRadius x:Key="DotCornerRadius">2</CornerRadius>')
    lines.append(f'    <sys:Double x:Key="RowRadiusValue">{t["rowRadius"]}</sys:Double>')
    lines.append(f'    <Thickness x:Key="TitleDecorThickness">0,0,0,{t["decorW"]}</Thickness>')
    lines.append(f'    <FontFamily x:Key="NumberFontFamily">{FONT[t["num"]]}, Segoe UI, Microsoft YaHei UI</FontFamily>')
    lines.append('</ResourceDictionary>')
    return '\n'.join(lines) + '\n'
out = sys.argv[1]
for (th, mode), t in T.items():
    with open(os.path.join(out, f'{th}.{mode}.xaml'), 'w', encoding='utf-8', newline='\n') as f: f.write(gen(t))
print('ok')
