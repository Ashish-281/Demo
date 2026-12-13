# Check an integration before upgrading

Create a test folder with 51 visible files and record their IDs. Run the client without an explicit page limit.

In version 1.2, a full first page contains 50 files. Verify that the client follows the cursor and returns the remaining file. Compare the final ID set with the original list.

If only 50 IDs appear, update the loop before rollout. Raising the limit to 100 would hide the problem until the folder grows again.
