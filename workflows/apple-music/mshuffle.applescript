on run
  try
    tell application "System Events"
      if not (exists process "Music") then
        display notification "Music is not running" with title "Music shuffle"
        return "Music is not running"
      end if
    end tell

    tell application "Music"
      set currentState to shuffle enabled
      if currentState is true then
        set shuffle enabled to false
      else
        set shuffle enabled to true
      end if
      delay 1
      set actualState to shuffle enabled
    end tell

    if actualState is true then
      set stateText to "on"
    else
      set stateText to "off"
    end if
    display notification ("Music shuffle: " & stateText) with title "Music shuffle"
    if actualState is true then
      return "true"
    else
      return "false"
    end if
  on error errMsg
    display notification errMsg with title "Music shuffle"
    return errMsg as text
  end try
end run
