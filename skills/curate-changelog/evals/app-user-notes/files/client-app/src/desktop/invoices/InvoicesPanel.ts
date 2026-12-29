export const invoicesPanel = hoistCmp.factory({
    render() {
        return panel({
            title: 'Invoices',
            tbar: [exportButton({text: 'Export'}), clientPicker()],
            item: grid()
        });
    }
});
