# Script Runner test script
cmd("MEDIAMTX EXAMPLE")
wait_check("MEDIAMTX STATUS BOOL == 'FALSE'", 5)
