/*
    La complexitée quadratique évoluera en fonction d'un exposant de l'entrée.
*/

function polynomialFunction(arr)
{
    // La complexité de cette algorithme contient donc des constantes que l'on ne prend pas en compte.
    // Ainsi que trois O(N), ce qui donne O(N * N * N) soit O(N^3)
    for(let i = 0; i < arr.length; i++) // O(N) au plus l'array sera grand au plus la fonction prendra du temps.
    {
        for(let j = 0; j < arr.length; j++) // O(N)
        {
            for(let h = 0; h < arr.length; h++) // O(N)
            {
                console.log(arr.length);    // O(1)
                let test = ((2000 * 5) / 2) + arr.length; // O(1)
                console.log(test); // O(1)
            }
        }
    }
}

function polynomialFunction2(arr, arr2)
{
    // La complexité de cette algorithme contient donc des constantes que l'on ne prend pas en compte.
    // Ainsi que trois O(N), ce qui donne O(N * N) soit O(N^2)
    for(let j = 0; j < arr.length; j++) // O(N)
    {
        for(let h = 0; h < arr2.length; h++) // O(N)
        {
            console.log(arr.length);    // O(1)
            let test = ((2000 * 5) / 2) + arr.length; // O(1)
            console.log(test); // O(1)
        }
    }
}