# PoraUI (BloodHeroUI) Component Reference

Compiler-verified signatures inside namespace `poraui` (PoraUI `v0.2.0`, from `https://porabuild.com/bloodheroui/llms.txt` → `/poraui/llms.txt`). Qualify calls with `poraui.` and pass a stable `key`. For spec struct fields, run `blood show --docs poraui.<Type>`.

## Display

```blood
pub fn alert<Msg>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, spec: Alert, move dismiss: Option<Msg>)
pub fn avatar<Msg>(mut v: ui.View<Msg>, key: str, name: str, t: poraui.theme.Theme, spec: Avatar)
pub fn card<Msg>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, spec: Card, body: (mut ui.View<Msg>) -> ())
pub fn empty_state<Msg>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, spec: EmptyState, actions: (mut ui.View<Msg>) -> ())
pub fn pora_icon<Msg>(mut v: ui.View<Msg>, key: str, name: poraui.theme.IconName, size: f32, tint: poraui.core.RgbaColor, label: str)
pub fn progress_circle<Msg>(mut v: ui.View<Msg>, key: str, label: str, value: f32, t: poraui.theme.Theme, spec: ProgressCircle)
pub fn scroll_shadow<Msg>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, size: ui.Size, fade: f32, body: (mut ui.View<Msg>) -> ())
pub fn separator<Msg>(mut v: ui.View<Msg>, key: str, direction: poraui.core.Orientation, t: poraui.theme.Theme)
pub fn skeleton<Msg>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, width: f32, height: f32)
pub fn spinner<Msg>(mut v: ui.View<Msg>, key: str, label: str, t: poraui.theme.Theme, color: poraui.core.Color, size: f32)
pub fn surface<Msg>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, level: Surface, layout: ui.Box, body: (mut ui.View<Msg>) -> ())
pub fn table<Msg: std.Clone>(mut v: ui.View<Msg>, key: str, c: Collection, columns: [TableColumn], t: poraui.theme.Theme, spec: ListBox, send: (ListEvent) -> Msg)
pub fn typography<Msg>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, spec: Typography)
```

## Buttons & Navigation

```blood
pub fn accordion<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, items: [Item], expanded: poraui.core.SelectedKeys, t: poraui.theme.Theme, spec: Disclosure, send: (u64) -> Msg)
pub fn badge<Msg>(mut v: ui.View<Msg>, key: str, value: str, t: poraui.theme.Theme, color: poraui.core.Color, body: (mut ui.View<Msg>) -> ())
pub fn breadcrumbs<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, items: [Item], t: poraui.theme.Theme, send: (u64) -> Msg)
pub fn button<Msg>(mut v: ui.View<Msg>, key: str, label: str, t: poraui.theme.Theme, spec: Button, move press: Msg)
pub fn button_group<Msg>(mut v: ui.View<Msg>, key: str, direction: poraui.core.Orientation, body: (mut ui.View<Msg>) -> ())
pub fn chip<Msg>(mut v: ui.View<Msg>, key: str, label: str, t: poraui.theme.Theme, spec: Chip)
pub fn close_button<Msg>(mut v: ui.View<Msg>, key: str, label: str, t: poraui.theme.Theme, move press: Msg)
pub fn disclosure<Msg>(mut v: ui.View<Msg>, key: str, title: str, expanded: bool, t: poraui.theme.Theme, spec: Disclosure, move toggle: Msg, body: (mut ui.View<Msg>) -> ())
pub fn disclosure_group<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, items: [Item], expanded: poraui.core.SelectedKeys, t: poraui.theme.Theme, spec: DisclosureGroup, send: (DisclosureGroupEvent) -> Msg)
pub fn kbd<Msg>(mut v: ui.View<Msg>, key: str, chord: str, t: poraui.theme.Theme)
pub fn link<Msg>(mut v: ui.View<Msg>, key: str, label: str, color: poraui.core.Color, disabled: bool, t: poraui.theme.Theme, move open: Msg)
pub fn pagination<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, page: u64, total: u64, t: poraui.theme.Theme, send: (u64) -> Msg)
pub fn tabs<Msg>(mut v: ui.View<Msg>, key: str, items: [Item], active: u64, t: poraui.theme.Theme, spec: Tabs, send: (Navigation) -> Msg)
pub fn tag_group<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, items: [Item], selected: poraui.core.SelectedKeys, t: poraui.theme.Theme, send: (u64) -> Msg)
pub fn toggle_button<Msg>(mut v: ui.View<Msg>, key: str, label: str, selected: bool, t: poraui.theme.Theme, spec: Button, move toggle: Msg)
pub fn toggle_button_group<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, items: [Item], selected: poraui.core.SelectedKeys, t: poraui.theme.Theme, spec: ToggleButtonGroup, send: (ToggleGroupEvent) -> Msg)
pub fn toolbar<Msg>(mut v: ui.View<Msg>, key: str, name: str, t: poraui.theme.Theme, body: (mut ui.View<Msg>) -> ())
```

## Forms

```blood
pub fn checkbox<Msg>(mut v: ui.View<Msg>, key: str, label: str, checked: bool, t: poraui.theme.Theme, spec: Choice, move change: Msg)
pub fn checkbox_group<Msg>(mut v: ui.View<Msg>, key: str, items: [Item], selected: poraui.core.SelectedKeys, t: poraui.theme.Theme, spec: Choice, send: (u64) -> Msg)
pub fn field<Msg>(mut v: ui.View<Msg>, key: str, title: str, required: bool, t: poraui.theme.Theme, body: (mut ui.View<Msg>) -> ())
pub fn fieldset<Msg>(mut v: ui.View<Msg>, key: str, legend: str, t: poraui.theme.Theme, body: (mut ui.View<Msg>) -> ())
pub fn form<Msg>(mut v: ui.View<Msg>, key: str, name: str, t: poraui.theme.Theme, move submit: Msg, body: (mut ui.View<Msg>) -> ())
pub fn input<Msg>(mut v: ui.View<Msg>, key: str, hint: str, value: str, t: poraui.theme.Theme, spec: Input, send: (move str) -> Msg)
pub fn input_group<Msg>(mut v: ui.View<Msg>, key: str, hint: str, value: str, affixes: Affixes, t: poraui.theme.Theme, spec: Input, send: (move str) -> Msg)
pub fn input_otp<Msg>(mut v: ui.View<Msg>, key: str, value: str, digits: u64, t: poraui.theme.Theme, spec: Input, send: (move str) -> Msg)
pub fn label<Msg>(mut v: ui.View<Msg>, key: str, value: str, required: bool, t: poraui.theme.Theme)
pub fn list_box<Msg: std.Clone>(mut v: ui.View<Msg>, key: str, c: Collection, t: poraui.theme.Theme, spec: ListBox, send: (ListEvent) -> Msg)
pub fn meter<Msg>(mut v: ui.View<Msg>, key: str, label: str, value: f32, t: poraui.theme.Theme, spec: Progress)
pub fn number_field<Msg>(mut v: ui.View<Msg>, key: str, name: str, s: NumberFieldState, t: poraui.theme.Theme, spec: Input, send: (move NumberEvent) -> Msg)
pub fn progress_bar<Msg>(mut v: ui.View<Msg>, key: str, label: str, value: Option<f32>, t: poraui.theme.Theme, spec: Progress)
pub fn radio_group<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, items: [Item], selected: u64, t: poraui.theme.Theme, spec: Choice, send: (Navigation) -> Msg)
pub fn search_field<Msg>(mut v: ui.View<Msg>, key: str, hint: str, value: str, t: poraui.theme.Theme, spec: Input, send: (move str) -> Msg)
pub fn slider<Msg>(mut v: ui.View<Msg>, key: str, label: str, value: f32, t: poraui.theme.Theme, spec: Slider, send: (f32) -> Msg)
pub fn switch<Msg>(mut v: ui.View<Msg>, key: str, label: str, checked: bool, t: poraui.theme.Theme, spec: Choice, move change: Msg)
pub fn switch_group<Msg>(mut v: ui.View<Msg>, key: str, items: [Item], selected: poraui.core.SelectedKeys, t: poraui.theme.Theme, spec: SwitchGroup, send: (u64) -> Msg)
pub fn text_area<Msg>(mut v: ui.View<Msg>, key: str, name: str, s: TextAreaState, height: f32, t: poraui.theme.Theme, spec: Input, send: (move ui.FieldChange) -> Msg)
```

## Overlays

```blood
pub fn alert_dialog<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, spec: AlertDialog, move dismiss: Msg, move confirm: Msg)
pub fn autocomplete<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, label: str, s: PickerState, t: poraui.theme.Theme, spec: Picker, send: (move PickerEvent) -> Msg)
pub fn combo_box<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, label: str, s: PickerState, t: poraui.theme.Theme, spec: Picker, send: (move PickerEvent) -> Msg)
pub fn command_palette<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, s: PickerState, t: poraui.theme.Theme, spec: Picker, send: (move PickerEvent) -> Msg)
pub fn drawer<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, title: str, side: DrawerSide, t: poraui.theme.Theme, spec: Panel, move dismiss: Msg, body: (mut ui.View<Msg>) -> ())
pub fn dropdown<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, label: str, s: PickerState, t: poraui.theme.Theme, spec: Picker, send: (move PickerEvent) -> Msg)
pub fn hover_card<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, spec: Popover, move dismiss: Msg, body: (mut ui.View<Msg>) -> ())
pub fn modal<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, title: str, t: poraui.theme.Theme, spec: Panel, move dismiss: Msg, body: (mut ui.View<Msg>) -> ())
pub fn popover<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, t: poraui.theme.Theme, spec: Popover, move dismiss: Msg, body: (mut ui.View<Msg>) -> ())
pub fn select<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, label: str, s: PickerState, t: poraui.theme.Theme, spec: Picker, send: (move PickerEvent) -> Msg)
pub fn toast<Msg>(mut v: ui.View<Msg>, notice: Toast, t: poraui.theme.Theme, move dismiss: Msg)
pub fn tooltip<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, message: str, t: poraui.theme.Theme, spec: Popover, move dismiss: Msg)
```

## Colors

```blood
pub fn color_area<Msg>(mut v: ui.View<Msg>, key: str, p: poraui.core.PickerColor, t: poraui.theme.Theme, spec: ColorArea, send: (poraui.core.PickerColor) -> Msg)
pub fn color_field<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, name: str, s: ColorPickerState, t: poraui.theme.Theme, spec: Input, send: (move ColorEvent) -> Msg)
pub fn color_picker<Msg: std.Clone + std.Storable>(mut v: ui.View<Msg>, key: str, label: str, s: ColorPickerState, t: poraui.theme.Theme, spec: ColorPicker, send: (move ColorEvent) -> Msg)
pub fn color_slider<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, label: str, p: poraui.core.PickerColor, t: poraui.theme.Theme, spec: ColorSlider, send: (poraui.core.PickerColor) -> Msg)
pub fn color_swatch<Msg>(mut v: ui.View<Msg>, key: str, p: poraui.core.PickerColor, size: f32, t: poraui.theme.Theme)
pub fn color_swatch_picker<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, palette: [poraui.core.PickerColor], selected: poraui.core.PickerColor, t: poraui.theme.Theme, send: (move ColorEvent) -> Msg)
```

## Dates & Times

```blood
pub fn calendar<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, nav: poraui.core.CalendarNavState, selected: Option<poraui.core.DateValue>, t: poraui.theme.Theme, spec: Calendar, send: (CalendarEvent) -> Msg)
pub fn calendar_year_picker<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, state: poraui.core.YearPickerState, selected_year: Option<i32>, t: poraui.theme.Theme, spec: CalendarYearPicker, send: (YearPickerEvent) -> Msg)
pub fn date_field<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, state: poraui.core.DateFieldState, t: poraui.theme.Theme, spec: Input, send: (move SegmentEvent) -> Msg)
pub fn date_picker<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, s: DatePickerState, t: poraui.theme.Theme, spec: DatePicker, send: (move DateEvent) -> Msg)
pub fn date_range_picker<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, s: DatePickerState, t: poraui.theme.Theme, spec: DatePicker, send: (move DateEvent) -> Msg)
pub fn range_calendar<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, nav: poraui.core.CalendarNavState, state: poraui.core.DateRangePickerState, t: poraui.theme.Theme, spec: Calendar, send: (CalendarEvent) -> Msg)
pub fn time_field<Msg: std.Storable>(mut v: ui.View<Msg>, key: str, state: poraui.core.TimeFieldState, display_mode: TimeField, t: poraui.theme.Theme, spec: Input, send: (move SegmentEvent) -> Msg)
```

## Charts

```blood
pub fn line_chart<Msg>(mut v: ui.View<Msg>, key: str, title: str, data: ChartData, state: ChartState, t: poraui.theme.Theme, spec: Chart, send: (ChartEvent) -> Msg)
pub fn area_chart<Msg>(mut v: ui.View<Msg>, key: str, title: str, data: ChartData, state: ChartState, t: poraui.theme.Theme, spec: Chart, send: (ChartEvent) -> Msg)
pub fn bar_chart<Msg>(mut v: ui.View<Msg>, key: str, title: str, data: ChartData, state: ChartState, t: poraui.theme.Theme, spec: Chart, send: (ChartEvent) -> Msg)
pub fn pie_chart<Msg>(mut v: ui.View<Msg>, key: str, title: str, data: ChartData, state: ChartState, t: poraui.theme.Theme, spec: Pie, send: (ChartEvent) -> Msg)
pub fn donut_chart<Msg>(mut v: ui.View<Msg>, key: str, title: str, data: ChartData, state: ChartState, t: poraui.theme.Theme, spec: Pie, send: (ChartEvent) -> Msg)
pub fn radar_chart<Msg>(mut v: ui.View<Msg>, key: str, title: str, data: ChartData, state: ChartState, t: poraui.theme.Theme, spec: Radar, send: (ChartEvent) -> Msg)
pub fn radial_chart<Msg>(mut v: ui.View<Msg>, key: str, title: str, data: ChartData, state: ChartState, t: poraui.theme.Theme, spec: Radial, send: (ChartEvent) -> Msg)
pub fn sparkline<Msg>(mut v: ui.View<Msg>, key: str, label: str, data: ChartData, t: poraui.theme.Theme, spec: Sparkline)
```
