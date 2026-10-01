# Writing patterns from the supplied ticket examples

These are generalized style examples. Bracketed values are illustrative slots, never defaults for a live update. Use only the portions relevant to the current request.

## Change with validation pending

I've updated the Brand filter to use `[source]` and added `[column]` to the Calendar table in the semantic model. The data looks consistent with the previous version, but stakeholder validation is still pending.

Dev version: [Report](<provided report URL>)

[Attach screenshot — updated report filters]

The filters are locked.

Include the final sentence only when the current notes or screenshot support it. “Looks consistent” is not proof that totals were validated.

## Refresh schedule

I've added semantic model refreshes at [provided times and time zone], as requested by [provided names].

[Attach screenshot — configured refresh schedule]

We still need to move the schedule to the production semantic model once [dependency] is complete.

Preserve a difference between a requested schedule and the configured schedule. If they conflict, do not describe the configuration as satisfying the request without clarification.

## Investigation

I've checked the available history for `[table]` in the Gold and Silver layers and haven't found records for [year] in the versions checked.

Gold layer:

[Attach screenshot — available table history]

Version [number] is no longer available. The earliest accessible version I checked contains [observed result].

[Attach screenshot — historical query result]

The blank dashboard value corresponds to NULL records in [source], which are not currently filtered out. This is separate from the missing [actuals or targets] issue. [Grounded next step or question.]

The supplied historical discussion shows why this distinction matters: an investigation of missing targets did not answer a stakeholder's later clarification about missing actual revenue. Do not repeat that conflation. Do not infer an entire layer's history from a screenshot of another layer.

## Known limitation

I've enabled refresh on open for the pivot table in [workbook]. It should pull the latest data when the file opens, but the previously reported cache inconsistency may still occur.

[Attach screenshot — pivot table refresh setting]

Use “I've enabled” only if the user confirms the change or current evidence supports it. If still in progress, write “I'm enabling…”.

## Release and rollback

Initiating the release process. PowerShell commands to switch the report's semantic model:

**Release**

**Workspace:** `[workspace ID]`  
**Target semantic model:** `[model name]` — `[target model ID]`  
**Power BI report:** `[report ID]`

```powershell
Invoke-PowerBIRestMethod -Url "groups/[workspace ID]/reports/[report ID]/Rebind" -Method Post -Body '{"datasetId":"[target model ID]"}'
```

**Rollback**

**Original semantic model:** `[model name]` — `[original model ID]`

```powershell
Invoke-PowerBIRestMethod -Url "groups/[workspace ID]/reports/[report ID]/Rebind" -Method Post -Body '{"datasetId":"[original model ID]"}'
```

This is a formatting example, not an executable script. Populate only from the current task. Keep supplied syntax intact unless asked to generate or repair commands. Do not imply the release completed.

## Closure

No further issues have been reported by [names]. Closing the ticket.

Use only if current notes explicitly support closure. If validation is pending, say so instead.
