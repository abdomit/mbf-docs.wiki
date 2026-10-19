# Bunch Bank Control (Version 1.3)

![](images/bunch_waveforms_13.png)

This panel shows the control configuration for a single bunch bank.  The bunch control is determined by three waveforms, which can written to directly as waveform PVs, or can be individually edited using the controls on this page.  These are the three waveform PVs (each prefixed with `$(device):$(axis)`, with `n` from 0 to 3):

<table>
<tr>
<th>Title</th>
<th>PV</th>
<th>Description</th>
</tr>
<tr>
<td>Bunch FIR Select</td>
<td>

`:BUN:n:FIRWF_S`
</td>
<td>Determines which of the four available bunch by bunch filters is active on each bunch.</td>
</tr>
<tr>
<td>Output Selection</td>
<td>

`:BUN:n:OUTWF_S`
</td>
<td>

Determines which outputs are selected for each bunch.  The output selection is a bit mask of sources:

| **Bit** | **Source** |
|---------|------------|
| 1 | Bunch by bunch FIR output.  Select this for normal feedback on this bunch. |
| 2 | Fixed frequency NCO output.  Select this for programmable fixed frequency excitation on this bunch. |
| 4 | Swept NCO output.  Select this for swept frequency excitation under sequencer control.  Note that this source will be zero when the sequencer is inactive. |
| 8 | Tune PLL output.  Select this for the tune PLL NCO. |

</td>
</tr>
<tr>
<td>Bunch Gains</td>
<td>

`:BUN:n:GAINWF_S`
</td>
<td>Individual bunch gains, should be a number in the range -1 to 1 for each bunch.</td>
</tr>
</table>

The bottom right of this screen, labelled "Settings", shows a summary of the three waveforms, as described in the Bunch Bank section of the [Sequencer and Bunch Control](mbf-Sequencer-and-Bunch-Control) page.

## Bunch Waveform Setting

The rest of this screen is provided for manual configuration of bunch control settings.  Down the right hand side, each of three sets of controls ("Set FIR", "Set DAC out", "Set DAC gain") allows a selected set of bunch to be set to the selected value, and at the bottom left ("Set Bunches") allows the bunch selection to be set and all three waveforms to be programmed in a single action.

The section "Set Bunches" provides the following PVs:

| Title | PV | Description |
|-------|----|-------------|
|  | `:BUN:n:BUNCH_SELECT_S` | This field can be set to a string describing the bunches to be modified by the buttons "Set All", "Set FIR", "Set DAC", and "Set gain".  The exact syntax of this string is described below.  If an invalid value is written the write is rejected and the Status field below is updated with a description of the format error. |
| Status | `:BUN:n:SELECT_STATUS` | After a successful write to `:BUNCH_SELECT_S` this field reads "Ok".  After any unsuccessful write this field has minor severity and shows a description of the reason why the write was rejected. |

The three groups on the side enable control of the corresponding waveform.

| Name | PV | Description |
|------|----|-------------|
| Set FIR | `:BUN:n:FIR_SELECT_S` | Chooses the FIR selection that will be written to the selected bunches when the "Set FIR" button is pressed. |
|  | `:BUN:n:FIRWF:SET_S` | Updates the selected bunches of `:BUN:n:FIRWF_S` with the selected value. |
| Set DAC out | `:BUN:n:DAC_SELECT_S` | Chooses the DAC output selection that will be written to the selected bunches when the "Set DAC" button is pressed. |
|  | `:BUN:n:OUTWF:SET_S` | Updates the selected bunches of `:BUN:n:OUTWF_S` with the selected value. |
| Set DAC gain | `:BUN:n:GAIN_SELECT_S` | Chooses the DAC gain selection that will be written to the selected bunches when the "Set gain" button is pressed. |
|  | `:BUN:n:GAINWF:SET_S` | Updates the selected bunches of `:BUN:n:GAINWF_S` with the selected value. |

### Bunch Select Syntax

The string written to the `:BUNCH:SELECT_S` PV determines the range of bunches that will be modified by the "Set" PVs.  This string is either a single `:` character, selecting all bunches, or is a sequence of numbers or ranges or "skip ranges".  A formal syntax can be written thus:

```text
bunch_select = all | range range+
all = ":"
range = bunch | start ":" end | start ":" step ":" end
```

The various syntactic options are described below:

| Syntax | Meaning |
|--------|---------|
| `:` | Selects all bunches |
| _bunch_ | Selects the specified single _bunch_ |
| _start_`:`_end_ | Selects the inclusive range of bunches from _start_ to _end_ |
| _start_`:`_step_`:`_end_ | Selects bunches starting from _start_ spaced at intervals of _step_ extending until but not after _end_. |

Valid examples are:

<table>
<tr>
<td>

`:`
</td>
<td>Selects all bunches</td>
</tr>
<tr>
<td>

`1 2 5 6`
</td>
<td>Selects four named bunches</td>
</tr>
<tr>
<td>

`0:935`
</td>
<td>Also selects all bunches (at DLS with 936 bunch ring)</td>
</tr>
<tr>
<td>

`0:100 200:300`
</td>
<td>Selects two ranges of numbers for a total of 202 selected bunches.</td>
</tr>
<tr>
<td>

`0:5:20`
</td>
<td>Same as selection "0 5 10 15 20".</td>
</tr>
</table>

