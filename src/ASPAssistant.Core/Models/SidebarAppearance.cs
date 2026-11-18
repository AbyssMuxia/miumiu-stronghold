// Modified for ASP Assistant Arknights on 2026-11-12; see NOTICE.
using System.Text.Json.Serialization;

namespace ASPAssistant.Core.Models;

public enum UiScaleTarget { Codex, Tracking, Lineups, RunInfo, LineupEditor, OperatorPicker }

/// <summary>
/// Side panel look: the single 缪尔赛思 palette, shown in its day or night variant.
/// (终端 / 乌萨斯 / 可露希尔) is a shop-recognition setting only and no longer changes the look.
/// </summary>
public sealed class SidebarAppearance
{
    [JsonPropertyName("uiScale")]
    public double UiScale { get; set; } = 1;

    [JsonPropertyName("scaleOverrides")]
    public Dictionary<UiScaleTarget, double> ScaleOverrides { get; set; } = [];

    public double ScaleFor(UiScaleTarget target, double inheritedScale)
        => ScaleOverrides.TryGetValue(target, out var scale) ? scale : inheritedScale;

    /// <summary>Night variant of the palette; the day variant is the default. Saved as "nightMode".</summary>
    [JsonPropertyName("nightMode")]
    public bool NightMode { get; set; }
}
