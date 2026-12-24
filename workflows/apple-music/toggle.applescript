on run
  try
    tell application "System Events"
      if not (exists process "Music") then
        display notification "Music is not running" with title "Music repeat"
        return "Music is not running"
      end if
    end tell

    tell application "Music"
      set currentMode to song repeat
      if currentMode is off then
        set song repeat to all
        set nextMode to "all"
      else if currentMode is all then
        set song repeat to one
        set nextMode to "one"
      else
        set song repeat to off
        set nextMode to "off"
      end if
      delay 1
      set actualMode to song repeat as text
    end tell

    display notification ("Music repeat: " & actualMode) with title "Music repeat"
    return actualMode
  on error errMsg
    display notification errMsg with title "Music repeat"
    return errMsg as text
  end try
end run
