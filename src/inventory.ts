export function checkStock(itemId: string): number {
    console.log(`Checking stock for item ${itemId}`);
    return 42;
}

export function updateStock(itemId: string, quantity: number): boolean {
    console.log(`Updating stock for item ${itemId} to ${quantity}`);
    return true;
}
