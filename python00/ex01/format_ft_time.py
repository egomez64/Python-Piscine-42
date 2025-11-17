import datetime

epoch = datetime.datetime.fromtimestamp(0) # January 1 1970 at 00h00
today = datetime.datetime.now()
diff = today - epoch
diff = diff.total_seconds()
seconds = f"{diff:,.4f}" # create an f_string who will formats the number of seconds with commas for thousands and 4 decimal places.
sicentific_seconds = f"{diff:.2e}" # also an f_string but this time the format is the scientific notation

printable_epoch = epoch.strftime("%B %-d, %Y") # convert "11 03 2001" into "November 03 2001"
printable_today = today.strftime("%b %-d %Y")# convert "11 03 2001" into "Nov 03 2001"

print(f"Seconds since {printable_epoch} : {seconds} or {sicentific_seconds} in scientific notation")
print(printable_today)