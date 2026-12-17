To use this module:

1. Create expenses individually or within an expense sheet.
2. Submit the expenses for approval, either by clicking **Submit** on an individual
   expense (which creates/adds to an expense sheet and submits it) or by submitting an
   expense sheet directly.
3. Upon submission, the module validates the character length of each expense line
   description. Leading and trailing whitespace is excluded from the character count.
4. If any description is shorter than the configured minimum length, submission fails
   with an informative error message listing all offending expenses along with their
   current character length and the required minimum.
5. Update the short descriptions to meet the minimum character length requirement and
   submit again.
